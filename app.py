#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Dropbox Uploader + PDF Converter
Aplicação portátil para upload de arquivos e conversão JPG→PDF e DOCX→PDF
"""

import os
import sys
import logging
import threading
import webbrowser
from pathlib import Path
from datetime import datetime
from tkinter import Tk, Frame, Label, Button, filedialog, Text, Scrollbar, simpledialog, messagebox
from tkinter import ttk
from tkinterdnd2 import DND_FILES, TkinterDnD
import dropbox
from dropbox.exceptions import AuthError, ApiError
from PIL import Image
import traceback

# Configuração do Token Dropbox
DROPBOX_TOKEN = "sl.u.AGRUDT7EkXJRh0ox7SpL47XpgFiZOX6PBGsKqLjBt9B3LaytgBanDzx9AEBddKIBcQpe9CAWLKfilHJ87BBFSOJEU2shOki40o9nDj6QzPCCnpSL1FMm0-1_hrghc_h6XV9IahxEyIBrRnjvAMdGxExgn_mWMlaMiIeX4ex7TKHxX1PSMf8jX3ECQk6lzYHNneHNXJaKLG1zX6H0x_XJZr_lzoKoz-lEkN8YiGWZLTHW8MbH2yvYFHUKwWGl0-j3-W6o5ExnNE-T_qZ-7nZCY6M8sljnfMYtpIXDBwS40cnGDpK5XVClqtYCrsis_eny4idJHG3WcArW7yG43l37VggEibGvqOyyzoz5HjLleBxnjvBzi7BQ_kM0VHq-bkMUp6t01Oq9nMQ94VdJZbj68sVvnftoufNb6ETrdsxyYNHqZkScf_VjPDPfSD0_r887d-EGqpOLcs9WftmH3NgyYjcnkXgI2zIjCnCN29E0_262OfYJQy9XXcPwdmU269DFxKbQPhOiiAv_O3bG356nqcG4QWXvwmQvUO_WxzJG05T9VotCX282E0DmwWOJkKjepY8EyLkuZZeLWz3ZyAMScfoiaq_dlLetgk48DsziLNfJstftIjBYa2mouUVeGLnrBhzFv65NuUpBq9Hc3LG-K45-8Pn_JGHx7Ork-eQwvME_PONeAxXe90JWeMFe08_Na06Mxw44TuReNpgIXGZPjKgyxRjxRQw5blMwyKNbFiAtQi5u1Cx3nPdmYAo-mQKxxt3WgODiBws_GpimQ9z0kjRHuS2yrIQ-nOtsan56eR7YozKqdFyn1dEYcloBXW7CAUtCOO4uNq2vaJ4KU5JAPnAn43Tq8DFoFwm1yN81AQOS4aKsX8ZNAtxjNUGR1B27g5o_pxGxCr8nOWjkA2CJyRINhwG7gEXtZheOchk1nDJQuaNvbIhGIY7SlGhSgoMWKRT6_zfuaP9PrIBWX8N6Xay9j2oqC5V_BfUq548wYIdF-n68cwX5o7wv12euMS_EEemOOKvG_vlr_DGrFXJB_ibXLRxfaEGL8Sa-eFJqV8UY9HgEu2Jw2ODPpVxNSylOIJDNwZfMQ9Pw_EQsqLUlJs2ZvRYGtKPiDpSYww2yEa2dHOWI2ZuzxuAIE4gUTnlOrkz-5Bqv2k-sV2GLcqpxucxGuhEr9KGFh3L8pmm8EVXSUhevs5n0Z1MA5-gY1NRItQ3E7bEGmmZqXGnry0yS7wtq0MuldKUBPOFwclPhUxNYjxx1gwJuSTWMl9EQ88y065wduT7iQRBwRRp7lcGn3U4Kv-4aJ83u12N2kppqFTcLUtWdxXuVZuaf9kPWLiz5i3I"

def load_external_token():
    """Carrega token externo se estiver rodando como executável compilado"""
    global DROPBOX_TOKEN
    if getattr(sys, 'frozen', False):
        exe_dir = Path(sys.executable).parent
        token_file = exe_dir / 'dropbox_token.txt'
        if token_file.exists():
            try:
                with open(token_file, 'r', encoding='utf-8') as f:
                    external_token = f.read().strip()
                    if external_token:
                        DROPBOX_TOKEN = external_token
                        print(f"✅ Token carregado de: {token_file}")
            except Exception as e:
                print(f"⚠️  Erro ao carregar token externo: {e}")

# Carregar token externo se existir
load_external_token()

# Configuração de Logs
LOG_FILE = "upload.log"
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(LOG_FILE, encoding='utf-8'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


class DropboxPDFApp:
    """Aplicação principal com GUI moderna"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("📁 Dropbox Uploader + PDF Converter")
        self.root.geometry("700x700")
        self.root.resizable(False, False)
        self.root.configure(bg='#F5F5F5')
        
        # Variáveis de controle
        self.files_to_upload = []
        self.dropbox_client = None
        self.is_uploading = False
        
        # Configurar estilo moderno
        self.setup_styles()
        
        # Criar interface
        self.create_widgets()
        
        # Validar Dropbox na inicialização
        self.validate_dropbox()
        
        logger.info("Aplicação iniciada")
    
    def setup_styles(self):
        """Configura estilos modernos da interface"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Estilo para botões
        style.configure('Modern.TButton', 
                       font=('Segoe UI', 10, 'bold'),
                       padding=10)
        
        # Estilo para progress bar
        style.configure('Modern.Horizontal.TProgressbar',
                       troughcolor='#E0E0E0',
                       bordercolor='#4CAF50',
                       background='#4CAF50',
                       lightcolor='#4CAF50',
                       darkcolor='#4CAF50')
    
    def create_widgets(self):
        """Cria todos os elementos da interface"""
        
        # Frame principal
        main_frame = Frame(self.root, bg='#F5F5F5')
        main_frame.pack(fill='both', expand=True, padx=15, pady=15)
        
        # Cabeçalho com título
        header_frame = Frame(main_frame, bg='#FFFFFF', relief='flat')
        header_frame.pack(fill='x', pady=(0, 15))
        
        title_label = Label(header_frame, 
                           text="📁 Dropbox Uploader + PDF Converter",
                           font=('Segoe UI', 16, 'bold'),
                           bg='#FFFFFF',
                           fg='#1976D2',
                           pady=15)
        title_label.pack()
        
        # Área de Drag & Drop com design melhorado
        self.drop_frame = Frame(main_frame, 
                               bg='#FFFFFF',
                               relief='solid',
                               borderwidth=2,
                               highlightbackground='#E0E0E0',
                               highlightthickness=2)
        self.drop_frame.pack(fill='x', pady=(0, 15))
        
        # Container interno para centralizar conteúdo
        drop_container = Frame(self.drop_frame, bg='#FFFFFF')
        drop_container.pack(expand=False, padx=30, pady=25)
        
        # Ícone grande de upload
        icon_label = Label(drop_container,
                          text="📤",
                          font=('Segoe UI', 56),
                          bg='#FFFFFF',
                          fg='#1976D2')
        icon_label.pack(pady=(0, 10))
        
        # Título da área de drop
        drop_title = Label(drop_container,
                          text="Arraste arquivos ou pastas aqui",
                          font=('Segoe UI', 13, 'bold'),
                          bg='#FFFFFF',
                          fg='#333333')
        drop_title.pack(pady=(0, 4))
        
        # Texto descritivo
        drop_desc = Label(drop_container,
                         text="Ou clique em 'Selecionar' para escolher arquivos",
                         font=('Segoe UI', 10),
                         bg='#FFFFFF',
                         fg='#757575')
        drop_desc.pack(pady=(0, 8))
        
        # Formatos suportados
        formats_label = Label(drop_container,
                             text="Suporta: Todos os tipos de arquivo",
                             font=('Segoe UI', 9),
                             bg='#FFFFFF',
                             fg='#9E9E9E')
        formats_label.pack(pady=(0, 5))
        
        # Registrar Drag & Drop
        self.drop_frame.drop_target_register(DND_FILES)
        self.drop_frame.dnd_bind('<<Drop>>', self.handle_drop)
        
        # Frame de botões principais
        button_frame = Frame(main_frame, bg='#F5F5F5')
        button_frame.pack(fill='x', pady=(0, 12))
        
        # Botão Selecionar (pequeno, só ícone) - esquerda
        self.btn_select = Button(button_frame,
                                text="📂",
                                font=('Segoe UI', 11),
                                bg='#F5F5F5',
                                fg='#555555',
                                activebackground='#E0E0E0',
                                activeforeground='#333333',
                                relief='solid',
                                borderwidth=1,
                                padx=8,
                                pady=6,
                                cursor='hand2',
                                command=self.select_files)
        self.btn_select.pack(side='left', padx=(0, 4))
        
        # Botão Upload (principal) - centro
        self.btn_upload = Button(button_frame,
                                text="🚀  Enviar para Dropbox",
                                font=('Segoe UI', 10, 'bold'),
                                bg='#4CAF50',
                                fg='white',
                                activebackground='#388E3C',
                                activeforeground='white',
                                relief='flat',
                                padx=20,
                                pady=8,
                                cursor='hand2',
                                command=self.start_upload)
        self.btn_upload.pack(side='left', expand=True, fill='x', padx=(0, 4))
        
        # Botão Token (pequeno, só ícone) - direita
        self.btn_token = Button(button_frame,
                               text="🔑",
                               font=('Segoe UI', 11),
                               bg='#F5F5F5',
                               fg='#555555',
                               activebackground='#E0E0E0',
                               activeforeground='#333333',
                               relief='solid',
                               borderwidth=1,
                               padx=8,
                               pady=6,
                               cursor='hand2',
                               command=self.update_token)
        self.btn_token.pack(side='left')
        
        # Frame para botão JPG → PDF
        secondary_button_frame = Frame(main_frame, bg='#F5F5F5')
        secondary_button_frame.pack(fill='x', pady=(0, 15))
        
        # Botão JPG → PDF (largura total)
        self.btn_pdf = Button(secondary_button_frame,
                             text="📄  JPG → PDF",
                             font=('Segoe UI', 10, 'bold'),
                             bg='#FF9800',
                             fg='white',
                             activebackground='#F57C00',
                             activeforeground='white',
                             relief='flat',
                             padx=20,
                             pady=8,
                             cursor='hand2',
                             command=self.convert_jpg_to_pdf)
        self.btn_pdf.pack(fill='x')
        
        # Progress bar com label
        progress_container = Frame(main_frame, bg='#F5F5F5')
        progress_container.pack(fill='x', pady=(0, 12))
        
        progress_label = Label(progress_container,
                              text="Progresso do Upload:",
                              font=('Segoe UI', 9, 'bold'),
                              bg='#F5F5F5',
                              fg='#555555')
        progress_label.pack(anchor='w', pady=(0, 6))
        
        self.progress = ttk.Progressbar(progress_container,
                                       style='Modern.Horizontal.TProgressbar',
                                       mode='determinate')
        self.progress.pack(fill='x')
        
        # Frame de status com fundo branco
        status_frame = Frame(main_frame, bg='#FFFFFF', relief='solid', borderwidth=1)
        status_frame.pack(fill='x', pady=(0, 12))
        
        # Label de status
        self.status_label = Label(status_frame,
                                 text="Status: ⏳ Validando conexão...",
                                 font=('Segoe UI', 10, 'bold'),
                                 bg='#FFFFFF',
                                 fg='#1976D2',
                                 anchor='w',
                                 padx=10,
                                 pady=10)
        self.status_label.pack(fill='x')
        
        # Label para área de log
        log_title = Label(main_frame,
                         text="📋 Registro de Atividades:",
                         font=('Segoe UI', 9, 'bold'),
                         bg='#F5F5F5',
                         fg='#555555',
                         anchor='w')
        log_title.pack(anchor='w', pady=(0, 6))
        
        # Área de log (texto menor)
        log_frame = Frame(main_frame, bg='#FAFAFA', relief='solid', borderwidth=1)
        log_frame.pack(fill='both', expand=True)
        
        log_scroll = Scrollbar(log_frame, bg='#FAFAFA')
        log_scroll.pack(side='right', fill='y')
        
        self.log_text = Text(log_frame,
                            height=15,
                            font=('Consolas', 9),
                            bg='#FAFAFA',
                            fg='#333333',
                            relief='flat',
                            borderwidth=0,
                            padx=10,
                            pady=10,
                            yscrollcommand=log_scroll.set)
        self.log_text.pack(fill='both', expand=True)
        log_scroll.config(command=self.log_text.yview)
        
    def validate_dropbox(self):
        """Valida token do Dropbox na inicialização"""
        def validate():
            try:
                self.update_status("⏳ Validando Dropbox...", "#FFA726")
                self.dropbox_client = dropbox.Dropbox(DROPBOX_TOKEN)
                account = self.dropbox_client.users_get_current_account()
                
                msg = f"✅ Dropbox OK - Usuário: {account.name.display_name}"
                self.update_status(msg, "#4CAF50")
                self.log_message(msg)
                logger.info(f"Dropbox validado: {account.email}")
                self.btn_upload.config(state='normal')
                
            except AuthError:
                msg = "❌ ERRO: Token Dropbox inválido!"
                self.update_status(msg, "#F44336")
                self.log_message(msg)
                logger.error("Token Dropbox inválido")
                self.btn_upload.config(state='disabled')
                
            except Exception as e:
                msg = f"❌ Erro na validação: {str(e)}"
                self.update_status(msg, "#F44336")
                self.log_message(msg)
                logger.error(f"Erro validação Dropbox: {e}")
        
        # Executar em thread separada
        threading.Thread(target=validate, daemon=True).start()
    
    def handle_drop(self, event):
        """Manipula arquivos arrastados"""
        files = self.parse_drop_files(event.data)
        self.files_to_upload = files
        
        if files:
            count = len(files)
            msg = f"📂 {count} arquivo(s) selecionado(s)"
            self.update_status(msg, "#2196F3")
            
            # Mostrar preview dos arquivos
            preview = "\n".join([f"  • {Path(f).name}" for f in files[:5]])
            if count > 5:
                preview += f"\n  ... e mais {count - 5} arquivo(s)"
            self.log_message(f"Arquivos selecionados:\n{preview}")
            logger.info(f"{count} arquivo(s) selecionados via drag & drop")
    
    def parse_drop_files(self, data):
        """Parseia dados do drag & drop"""
        files = []
        
        # Remove chaves e separa por espaços (Windows retorna entre {})
        data = data.strip('{}')
        
        # Divide respeitando espaços dentro de caminhos
        parts = []
        current = ""
        in_braces = False
        
        for char in data:
            if char == '{':
                in_braces = True
            elif char == '}':
                in_braces = False
                if current:
                    parts.append(current.strip())
                    current = ""
            elif char == ' ' and not in_braces:
                if current:
                    parts.append(current.strip())
                    current = ""
            else:
                current += char
        
        if current:
            parts.append(current.strip())
        
        # Processa cada caminho
        for part in parts:
            part = part.strip('{}').strip()
            if not part:
                continue
                
            path = Path(part)
            
            if path.is_file():
                files.append(str(path))
            elif path.is_dir():
                # Adiciona todos os arquivos da pasta recursivamente
                for item in path.rglob('*'):
                    if item.is_file():
                        files.append(str(item))
        
        return files
    
    def select_files(self):
        """Abre diálogo para selecionar arquivos"""
        files = filedialog.askopenfilenames(
            title="Selecionar Arquivos",
            filetypes=[
                ("Todos os arquivos", "*.*"),
                ("Imagens", "*.jpg;*.jpeg;*.png;*.gif;*.bmp"),
                ("Documentos", "*.pdf;*.doc;*.docx;*.txt")
            ]
        )
        
        if files:
            self.files_to_upload = list(files)
            count = len(files)
            msg = f"📂 {count} arquivo(s) selecionado(s)"
            self.update_status(msg, "#2196F3")
            
            preview = "\n".join([f"  • {Path(f).name}" for f in files[:5]])
            if count > 5:
                preview += f"\n  ... e mais {count - 5} arquivo(s)"
            self.log_message(f"Arquivos selecionados:\n{preview}")
            logger.info(f"{count} arquivo(s) selecionados via diálogo")
    
    def start_upload(self):
        """Inicia processo de upload"""
        if not self.files_to_upload:
            self.update_status("⚠️ Nenhum arquivo selecionado!", "#FF9800")
            return
        
        if self.is_uploading:
            self.update_status("⏳ Upload em andamento...", "#FFA726")
            return
        
        if not self.dropbox_client:
            self.update_status("❌ Dropbox não conectado!", "#F44336")
            return
        
        # Executar upload em thread separada
        self.is_uploading = True
        self.btn_upload.config(state='disabled')
        self.btn_select.config(state='disabled')
        self.btn_pdf.config(state='disabled')
        
        thread = threading.Thread(target=self.upload_files, daemon=True)
        thread.start()
    
    def upload_files(self):
        """Faz upload dos arquivos para o Dropbox"""
        total = len(self.files_to_upload)
        uploaded = 0
        errors = 0
        
        try:
            self.progress['maximum'] = total
            self.progress['value'] = 0
            
            for i, file_path in enumerate(self.files_to_upload, 1):
                try:
                    file_name = Path(file_path).name
                    self.update_status(f"⏳ Enviando ({i}/{total}): {file_name}", "#FFA726")
                    
                    # Caminho no Dropbox
                    dropbox_path = f"/uploads/{file_name}"
                    
                    # Upload
                    with open(file_path, 'rb') as f:
                        self.dropbox_client.files_upload(
                            f.read(),
                            dropbox_path,
                            mode=dropbox.files.WriteMode.overwrite
                        )
                    
                    uploaded += 1
                    self.progress['value'] = i
                    self.log_message(f"✅ Enviado: {file_name}")
                    logger.info(f"Upload bem-sucedido: {file_name}")
                    
                except Exception as e:
                    errors += 1
                    error_msg = f"❌ Erro: {file_name} - {str(e)}"
                    self.log_message(error_msg)
                    logger.error(f"Erro no upload {file_name}: {e}")
            
            # Mensagem final
            if errors == 0:
                msg = f"✅ Upload concluído! {uploaded}/{total} arquivos enviados"
                color = "#4CAF50"
            else:
                msg = f"⚠️ Upload finalizado com erros: {uploaded} OK, {errors} falhas"
                color = "#FF9800"
            
            self.update_status(msg, color)
            self.log_message(msg)
            logger.info(f"Upload finalizado: {uploaded} sucesso, {errors} erros")
            
        except Exception as e:
            msg = f"❌ Erro crítico no upload: {str(e)}"
            self.update_status(msg, "#F44336")
            self.log_message(msg)
            logger.error(f"Erro crítico: {e}\n{traceback.format_exc()}")
        
        finally:
            self.is_uploading = False
            self.btn_upload.config(state='normal')
            self.btn_select.config(state='normal')
            self.btn_pdf.config(state='normal')
    
    def convert_jpg_to_pdf(self):
        """Converte arquivo JPG para PDF"""
        def convert():
            try:
                # Selecionar imagem
                file_path = filedialog.askopenfilename(
                    title="Selecionar Imagem JPG",
                    filetypes=[
                        ("Imagens JPG", "*.jpg;*.jpeg"),
                        ("Todas Imagens", "*.jpg;*.jpeg;*.png;*.bmp;*.gif")
                    ]
                )
                
                if not file_path:
                    return
                
                self.update_status(f"⏳ Convertendo {Path(file_path).name}...", "#FFA726")
                self.log_message(f"🔄 Iniciando conversão: {Path(file_path).name}")
                
                # Abrir imagem
                image = Image.open(file_path)
                
                # Converter para RGB se necessário
                if image.mode != 'RGB':
                    image = image.convert('RGB')
                
                # Gerar nome do PDF
                pdf_path = file_path.rsplit('.', 1)[0] + '.pdf'
                
                # Salvar como PDF (alta qualidade)
                image.save(pdf_path, 'PDF', resolution=300.0, quality=95)
                
                msg = f"✅ PDF criado: {Path(pdf_path).name}"
                self.update_status(msg, "#4CAF50")
                self.log_message(msg)
                logger.info(f"PDF criado: {pdf_path}")
                
            except Exception as e:
                msg = f"❌ Erro na conversão: {str(e)}"
                self.update_status(msg, "#F44336")
                self.log_message(msg)
                logger.error(f"Erro conversão PDF: {e}\n{traceback.format_exc()}")
        
        # Executar em thread separada
        threading.Thread(target=convert, daemon=True).start()
    
    def update_token(self):
        """Atualiza o token do Dropbox via interface"""
        # Perguntar se quer abrir o link primeiro
        response = messagebox.askyesno(
            "Gerar Token Dropbox",
            "Deseja abrir o site do Dropbox para gerar um novo token?\n\n" +
            "Você será direcionado para:\ndropbox.com/developers/apps\n\n" +
            "Lá:\n1. Clique no seu App\n" +
            "2. Settings → OAuth 2 → Generate\n" +
            "3. Copie o token completo",
            icon='question'
        )
        
        if response:
            # Abrir navegador
            webbrowser.open('https://www.dropbox.com/developers/apps')
            self.log_message("🌐 Abrindo navegador...")
            # Aguardar um pouco antes de mostrar o dialog
            self.root.after(2000, self._show_token_dialog)
        else:
            # Mostrar dialog imediatamente
            self._show_token_dialog()
    
    def _show_token_dialog(self):
        """Mostra o diálogo para colar o token (executado na main thread)"""
        # Solicitar novo token DIRETAMENTE na main thread (sem threading)
        new_token = simpledialog.askstring(
            "Colar Token Dropbox",
            "Cole o token gerado no Dropbox:",
            parent=self.root
        )
        
        if not new_token or not new_token.strip():
            return
        
        new_token = new_token.strip()
        
        # AGORA sim, processar o token em uma thread separada
        def process_token():
            global DROPBOX_TOKEN
            try:
                self.update_status("⏳ Validando novo token...", "#FF9800")
                self.log_message("🔄 Testando token...")
                
                # Validar token tentando conectar
                try:
                    test_client = dropbox.Dropbox(new_token)
                    account = test_client.users_get_current_account()
                    username = account.name.display_name
                    
                    self.log_message(f"✅ Token válido - Usuário: {username}")
                    
                except AuthError:
                    msg = "❌ Token inválido ou expirado!"
                    self.update_status(msg, "#F44336")
                    self.log_message(msg)
                    self.root.after(0, lambda: messagebox.showerror("Erro", "Token inválido!\nVerifique se copiou corretamente."))
                    return
                
                # Atualizar arquivo app.py (ou token externo se compilado)
                self.update_status("⏳ Atualizando arquivo...", "#FF9800")
                self.log_message("📝 Salvando novo token...")
                
                # Detectar se está rodando como executável compilado
                is_compiled = getattr(sys, 'frozen', False)
                
                if is_compiled:
                    # Rodando como .exe compilado - salvar token em arquivo externo
                    exe_dir = Path(sys.executable).parent
                    token_file = exe_dir / 'dropbox_token.txt'
                    
                    try:
                        with open(token_file, 'w', encoding='utf-8') as f:
                            f.write(new_token)
                        
                        msg = f"✅ Token atualizado! Usuário: {username}"
                        self.update_status(msg, "#4CAF50")
                        self.log_message(msg)
                        self.log_message("💡 Token salvo em: dropbox_token.txt")
                        
                        # Atualizar cliente Dropbox da aplicação
                        DROPBOX_TOKEN = new_token
                        self.dropbox_client = dropbox.Dropbox(new_token)
                        self.btn_upload.config(state='normal')
                        
                        self.root.after(0, lambda: messagebox.showinfo(
                            "Token Atualizado",
                            f"Token atualizado com sucesso!\nUsuário: {username}\n\n" +
                            "O token foi salvo e já está ativo.\n" +
                            "Arquivo: dropbox_token.txt"
                        ))
                        
                    except Exception as e:
                        msg = f"❌ Erro ao salvar token: {str(e)}"
                        self.update_status(msg, "#F44336")
                        self.log_message(msg)
                        self.root.after(0, lambda: messagebox.showerror("Erro", f"Não foi possível salvar o token:\n{str(e)}"))
                
                else:
                    # Rodando como script Python - editar app.py
                    app_file = Path(__file__)
                    
                    try:
                        with open(app_file, 'r', encoding='utf-8') as f:
                            content = f.read()
                        
                        # Substituir token (encontrar linha DROPBOX_TOKEN)
                        import re
                        pattern = r'DROPBOX_TOKEN = "sl.u.AGRUDT7EkXJRh0ox7SpL47XpgFiZOX6PBGsKqLjBt9B3LaytgBanDzx9AEBddKIBcQpe9CAWLKfilHJ87BBFSOJEU2shOki40o9nDj6QzPCCnpSL1FMm0-1_hrghc_h6XV9IahxEyIBrRnjvAMdGxExgn_mWMlaMiIeX4ex7TKHxX1PSMf8jX3ECQk6lzYHNneHNXJaKLG1zX6H0x_XJZr_lzoKoz-lEkN8YiGWZLTHW8MbH2yvYFHUKwWGl0-j3-W6o5ExnNE-T_qZ-7nZCY6M8sljnfMYtpIXDBwS40cnGDpK5XVClqtYCrsis_eny4idJHG3WcArW7yG43l37VggEibGvqOyyzoz5HjLleBxnjvBzi7BQ_kM0VHq-bkMUp6t01Oq9nMQ94VdJZbj68sVvnftoufNb6ETrdsxyYNHqZkScf_VjPDPfSD0_r887d-EGqpOLcs9WftmH3NgyYjcnkXgI2zIjCnCN29E0_262OfYJQy9XXcPwdmU269DFxKbQPhOiiAv_O3bG356nqcG4QWXvwmQvUO_WxzJG05T9VotCX282E0DmwWOJkKjepY8EyLkuZZeLWz3ZyAMScfoiaq_dlLetgk48DsziLNfJstftIjBYa2mouUVeGLnrBhzFv65NuUpBq9Hc3LG-K45-8Pn_JGHx7Ork-eQwvME_PONeAxXe90JWeMFe08_Na06Mxw44TuReNpgIXGZPjKgyxRjxRQw5blMwyKNbFiAtQi5u1Cx3nPdmYAo-mQKxxt3WgODiBws_GpimQ9z0kjRHuS2yrIQ-nOtsan56eR7YozKqdFyn1dEYcloBXW7CAUtCOO4uNq2vaJ4KU5JAPnAn43Tq8DFoFwm1yN81AQOS4aKsX8ZNAtxjNUGR1B27g5o_pxGxCr8nOWjkA2CJyRINhwG7gEXtZheOchk1nDJQuaNvbIhGIY7SlGhSgoMWKRT6_zfuaP9PrIBWX8N6Xay9j2oqC5V_BfUq548wYIdF-n68cwX5o7wv12euMS_EEemOOKvG_vlr_DGrFXJB_ibXLRxfaEGL8Sa-eFJqV8UY9HgEu2Jw2ODPpVxNSylOIJDNwZfMQ9Pw_EQsqLUlJs2ZvRYGtKPiDpSYww2yEa2dHOWI2ZuzxuAIE4gUTnlOrkz-5Bqv2k-sV2GLcqpxucxGuhEr9KGFh3L8pmm8EVXSUhevs5n0Z1MA5-gY1NRItQ3E7bEGmmZqXGnry0yS7wtq0MuldKUBPOFwclPhUxNYjxx1gwJuSTWMl9EQ88y065wduT7iQRBwRRp7lcGn3U4Kv-4aJ83u12N2kppqFTcLUtWdxXuVZuaf9kPWLiz5i3I"]+"'
                        new_line = f'DROPBOX_TOKEN = "sl.u.AGRUDT7EkXJRh0ox7SpL47XpgFiZOX6PBGsKqLjBt9B3LaytgBanDzx9AEBddKIBcQpe9CAWLKfilHJ87BBFSOJEU2shOki40o9nDj6QzPCCnpSL1FMm0-1_hrghc_h6XV9IahxEyIBrRnjvAMdGxExgn_mWMlaMiIeX4ex7TKHxX1PSMf8jX3ECQk6lzYHNneHNXJaKLG1zX6H0x_XJZr_lzoKoz-lEkN8YiGWZLTHW8MbH2yvYFHUKwWGl0-j3-W6o5ExnNE-T_qZ-7nZCY6M8sljnfMYtpIXDBwS40cnGDpK5XVClqtYCrsis_eny4idJHG3WcArW7yG43l37VggEibGvqOyyzoz5HjLleBxnjvBzi7BQ_kM0VHq-bkMUp6t01Oq9nMQ94VdJZbj68sVvnftoufNb6ETrdsxyYNHqZkScf_VjPDPfSD0_r887d-EGqpOLcs9WftmH3NgyYjcnkXgI2zIjCnCN29E0_262OfYJQy9XXcPwdmU269DFxKbQPhOiiAv_O3bG356nqcG4QWXvwmQvUO_WxzJG05T9VotCX282E0DmwWOJkKjepY8EyLkuZZeLWz3ZyAMScfoiaq_dlLetgk48DsziLNfJstftIjBYa2mouUVeGLnrBhzFv65NuUpBq9Hc3LG-K45-8Pn_JGHx7Ork-eQwvME_PONeAxXe90JWeMFe08_Na06Mxw44TuReNpgIXGZPjKgyxRjxRQw5blMwyKNbFiAtQi5u1Cx3nPdmYAo-mQKxxt3WgODiBws_GpimQ9z0kjRHuS2yrIQ-nOtsan56eR7YozKqdFyn1dEYcloBXW7CAUtCOO4uNq2vaJ4KU5JAPnAn43Tq8DFoFwm1yN81AQOS4aKsX8ZNAtxjNUGR1B27g5o_pxGxCr8nOWjkA2CJyRINhwG7gEXtZheOchk1nDJQuaNvbIhGIY7SlGhSgoMWKRT6_zfuaP9PrIBWX8N6Xay9j2oqC5V_BfUq548wYIdF-n68cwX5o7wv12euMS_EEemOOKvG_vlr_DGrFXJB_ibXLRxfaEGL8Sa-eFJqV8UY9HgEu2Jw2ODPpVxNSylOIJDNwZfMQ9Pw_EQsqLUlJs2ZvRYGtKPiDpSYww2yEa2dHOWI2ZuzxuAIE4gUTnlOrkz-5Bqv2k-sV2GLcqpxucxGuhEr9KGFh3L8pmm8EVXSUhevs5n0Z1MA5-gY1NRItQ3E7bEGmmZqXGnry0yS7wtq0MuldKUBPOFwclPhUxNYjxx1gwJuSTWMl9EQ88y065wduT7iQRBwRRp7lcGn3U4Kv-4aJ83u12N2kppqFTcLUtWdxXuVZuaf9kPWLiz5i3I"'
                        
                        if re.search(pattern, content):
                            new_content = re.sub(pattern, new_line, content)
                            
                            with open(app_file, 'w', encoding='utf-8') as f:
                                f.write(new_content)
                            
                            # Atualizar backup
                            backup_file = app_file.parent / 'dropbox_token_backup.txt'
                            if backup_file.exists():
                                with open(backup_file, 'r', encoding='utf-8') as f:
                                    backup_content = f.read()
                                
                                # Substituir token no backup
                                backup_lines = backup_content.split('\n')
                                for i, line in enumerate(backup_lines):
                                    if line.startswith('sl.'):
                                        backup_lines[i] = new_token
                                        break
                                
                                with open(backup_file, 'w', encoding='utf-8') as f:
                                    f.write('\n'.join(backup_lines))
                            
                            msg = f"✅ Token atualizado! Usuário: {username}"
                            self.update_status(msg, "#4CAF50")
                            self.log_message(msg)
                            self.log_message("ℹ️  Recompile o .exe para aplicar: python build_safe.py")
                            
                            # Perguntar se quer recompilar (executar na main thread)
                            def ask_recompile():
                                if messagebox.askyesno(
                                    "Token Atualizado",
                                    f"Token atualizado com sucesso!\nUsuário: {username}\n\n" +
                                    "Deseja recompilar o .exe agora?\n(Levará alguns minutos)"
                                ):
                                    # Recompilar em thread
                                    def rebuild():
                                        self.log_message("🔨 Recompilando... (aguarde)")
                                        self.update_status("⏳ Recompilando aplicação...", "#2196F3")
                                        
                                        import subprocess
                                        result = subprocess.run(
                                            [sys.executable, 'build_safe.py'],
                                            cwd=app_file.parent,
                                            capture_output=True,
                                            text=True
                                        )
                                        
                                        if result.returncode == 0:
                                            self.log_message("✅ Recompilação concluída!")
                                            self.update_status("✅ Aplicação recompilada com sucesso!", "#4CAF50")
                                            self.root.after(0, lambda: messagebox.showinfo("Sucesso", "Aplicação recompilada!\nNovo .exe disponível em dist/"))
                                        else:
                                            self.log_message("❌ Erro na recompilação")
                                            self.update_status("❌ Erro ao recompilar", "#F44336")
                                            self.root.after(0, lambda: messagebox.showerror("Erro", "Falha na recompilação.\nExecute build_safe.py manualmente."))
                                    
                                    threading.Thread(target=rebuild, daemon=True).start()
                            
                            self.root.after(0, ask_recompile)
                            
                            # Atualizar cliente Dropbox da aplicação
                            DROPBOX_TOKEN = new_token
                            self.dropbox_client = dropbox.Dropbox(new_token)
                            self.btn_upload.config(state='normal')
                            
                        else:
                            msg = "❌ Erro: Formato do arquivo alterado"
                            self.update_status(msg, "#F44336")
                            self.log_message(msg)
                            self.root.after(0, lambda: messagebox.showerror("Erro", "Não foi possível atualizar.\nEdite manualmente."))
                    
                    except Exception as e:
                        msg = f"❌ Erro ao atualizar app.py: {str(e)}"
                        self.update_status(msg, "#F44336")
                        self.log_message(msg)
                        self.root.after(0, lambda: messagebox.showerror("Erro", f"Erro ao atualizar arquivo:\n{str(e)}"))

                
            except Exception as e:
                msg = f"❌ Erro ao atualizar token: {str(e)}"
                self.update_status(msg, "#F44336")
                self.log_message(msg)
                logger.error(f"Erro update_token: {e}\n{traceback.format_exc()}")
                self.root.after(0, lambda: messagebox.showerror("Erro", f"Erro inesperado:\n{str(e)}"))
        
        # Processar token em thread separada
        threading.Thread(target=process_token, daemon=True).start()
    
    def update_status(self, message, color="#666666"):
        """Atualiza label de status"""
        def update():
            self.status_label.config(text=f"Status: {message}", fg=color)
        
        self.root.after(0, update)
    
    def log_message(self, message):
        """Adiciona mensagem ao log visual"""
        def add_log():
            timestamp = datetime.now().strftime("%H:%M:%S")
            self.log_text.insert('end', f"[{timestamp}] {message}\n")
            self.log_text.see('end')
        
        self.root.after(0, add_log)


def main():
    """Função principal"""
    try:
        # Criar janela com suporte a Drag & Drop
        root = TkinterDnD.Tk()
        app = DropboxPDFApp(root)
        root.mainloop()
        
    except Exception as e:
        logger.critical(f"Erro crítico na aplicação: {e}\n{traceback.format_exc()}")
        print(f"ERRO CRÍTICO: {e}")
        input("Pressione ENTER para fechar...")


if __name__ == "__main__":
    main()
