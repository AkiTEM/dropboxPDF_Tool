# 📁 Dropbox Uploader + PDF Converter

<div align="center">

![Python](https://img.shields.io/badge/Python-3.13-blue?logo=python&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-Windows-blue?logo=windows&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)
![Build](https://img.shields.io/badge/Build-Passing-brightgreen)

**Aplicação portátil para Windows com interface gráfica moderna para upload de arquivos no Dropbox e conversão de imagens para PDF.**

[🚀 Download](#-uso-rápido) • [📖 Documentação](#-para-desenvolvedores) • [🐛 Issues](https://github.com/AkiTEM/dropboxPDF_Tool/issues)

</div>

---

## ✨ Funcionalidades

- 🎯 **Upload Simplificado**: Arraste e solte arquivos ou pastas diretamente na interface
- 📄 **Conversão JPG → PDF**: Converte imagens JPG para PDF em alta qualidade (300 DPI)
- 🔄 **Atualização de Token**: Interface integrada para renovação do token Dropbox expirado
- 🌐 **Abertura Automática**: Link direto para o portal de desenvolvedores do Dropbox
- 📦 **Executável Único**: Aplicação portátil de ~24 MB, sem instalação necessária
- 🎨 **Interface Moderna**: Design limpo e intuitivo com drag & drop
- 📊 **Barra de Progresso**: Acompanhamento visual do upload em tempo real
- 📝 **Log Detalhado**: Registro completo de todas as operações

---

## 🎬 Demo

```
┌─────────────────────────────────────────────┐
│  📁 Dropbox Uploader + PDF Converter       │
├─────────────────────────────────────────────┤
│  Arraste arquivos aqui                      │
│  ou clique para selecionar                  │
│                                             │
│  [🚀 Upload] [➕ JPG→PDF] [🔑 Token]       │
│                                             │
│  Status: ✅ Dropbox OK - Usuário: Rafael   │
│  ━━━━━━━━━━━━━━━━━━━━━━░░░░░░░ 75%        │
│                                             │
│  Log:                                       │
│  ✅ Arquivo1.pdf enviado                    │
│  ✅ Arquivo2.jpg enviado                    │
│  🔄 Convertendo imagem.jpg...               │
└─────────────────────────────────────────────┘
```

---

## 🚀 Uso Rápido

### Para Usuários Finais

1. **Download**: Baixe `DropboxPDF_Tool.exe` da pasta `dist/`
2. **Execute**: Clique duas vezes no executável (não precisa instalar)
3. **Configure**: Token Dropbox já incluído (pode expirar após 4-6 horas)

#### Operações Principais

- **📤 Upload de Arquivos**:
  - Arraste arquivos/pastas para a janela
  - Clique em "🚀 Upload"
  - Arquivos enviados para: `Dropbox/uploads/`

- **📄 Conversão JPG → PDF**:
  - Clique em "➕ JPG → PDF"
  - Selecione uma imagem JPG
  - PDF gerado automaticamente (300 DPI, RGB)

- **🔑 Atualizar Token** (quando expirar):
  1. Clique em "🔑 Token"
  2. Escolha abrir o site do Dropbox (opcional)
  3. Gere novo token: `Settings → OAuth 2 → Generate`
  4. Cole o token no campo
  5. Token salvo em `dropbox_token.txt`

---

## 💻 Para Desenvolvedores

### 📋 Pré-requisitos

- Python 3.13+
- Windows 10/11
- Pip instalado

### 🔧 Instalação

```bash
# Clone o repositório
git clone https://github.com/AkiTEM/dropboxPDF_Tool.git
cd dropboxPDF_Tool

# Instale as dependências
pip install -r requirements.txt
```

### 🏗️ Compilando o Executável

```bash
# Opção 1: Script Python
python build_safe.py

# Opção 2: Script Batch (Windows)
build.bat

# Resultado em: dist\DropboxPDF_Tool.exe
```

### 📁 Estrutura do Projeto

```
dropboxPDF_Tool/
├── app.py                      # Código principal da aplicação
├── requirements.txt            # Dependências Python
├── build_safe.py              # Script de compilação (mantém dist/)
├── build.py                   # Script de compilação (limpa tudo)
├── build.bat                  # Atalho Windows para compilação
├── dropbox_token_backup.txt   # Backup do token (NÃO versionar!)
├── .gitignore                 # Arquivos ignorados pelo Git
├── README.md                  # Este arquivo
└── dist/                      # Executável compilado
    ├── DropboxPDF_Tool.exe    # Aplicação portátil
    └── dropbox_token.txt      # Token externo (gerado após atualizar)
```

### 🔐 Configuração do Token Dropbox

#### Gerando um Novo Token

1. Acesse: https://www.dropbox.com/developers/apps
2. Selecione seu App (ou crie um novo)
3. Vá em **Settings → OAuth 2**
4. Clique em **Generate** (Access Token)
5. Copie o token gerado (`sl.u.*` expira em 4-6 horas)

#### Atualizando o Token

**Método 1: Via Interface (Recomendado)** ⚡
- Execute o `.exe` → Botão "🔑 Token" → Cole novo token
- Token salvo automaticamente em `dropbox_token.txt`

**Método 2: Manual** 🔧
- Edite `app.py` linha 23: `DROPBOX_TOKEN = "seu_novo_token"`
- Recompile: `python build_safe.py`

---

## 🛠️ Tecnologias Utilizadas

| Tecnologia | Versão | Uso |
|------------|--------|-----|
| **Python** | 3.13 | Linguagem principal |
| **Tkinter** | Built-in | Interface gráfica |
| **TkinterDnD2** | 0.3.0+ | Drag & drop de arquivos |
| **Dropbox SDK** | 11.36.2+ | API oficial do Dropbox |
| **Pillow** | 10.4.0+ | Processamento de imagens |
| **PyInstaller** | 6.3.0+ | Compilação para executável |

### Arquitetura

```
┌─────────────────┐
│   Interface GUI │  ← Tkinter + TkinterDnD2
└────────┬────────┘
         │
    ┌────▼────┐
    │  App.py │  ← Lógica principal
    └────┬────┘
         │
    ┌────▼────────────────┐
    │  Módulos Externos   │
    ├─────────────────────┤
    │ • Dropbox SDK       │  ← Upload/Download
    │ • Pillow (PIL)      │  ← Conversão JPG→PDF
    │ • Threading         │  ← Operações async
    │ • Pathlib           │  ← Manipulação paths
    └─────────────────────┘
```

---

## 🐛 Problemas Comuns

<details>
<summary><b>Token inválido ao iniciar</b></summary>

**Causa**: Token expirado (4-6 horas de validade)  
**Solução**: Clique em "🔑 Token" e gere um novo
</details>

<details>
<summary><b>Executável não abre</b></summary>

**Causa**: Falta de dependências ou antivírus bloqueando  
**Solução**:
1. Execute via CMD: `DropboxPDF_Tool.exe` (verá erro detalhado)
2. Adicione exceção no Windows Defender
3. Recompile se necessário
</details>

<details>
<summary><b>Erro "window was deleted before visibility changed"</b></summary>

**Causa**: Dialogs Tkinter em threads separadas (já corrigido)  
**Solução**: Use a versão mais recente do repositório
</details>

<details>
<summary><b>Erro ao encontrar tkinterdnd2.dll</b></summary>

**Causa**: PyInstaller não incluiu DLLs necessárias  
**Solução**:
```bash
pip uninstall tkinterdnd2 -y
pip install tkinterdnd2 --no-cache-dir
python build_safe.py
```
</details>

<details>
<summary><b>Upload lento ou travando</b></summary>

**Causa**: Arquivos grandes ou conexão lenta  
**Solução**: Upload usa threads, mas arquivos >150MB podem travar. Divida em partes menores.
</details>

---

## 📝 Changelog

### v1.3.0 (11/02/2026)
- ✅ Correção: Botão Upload agora ativa corretamente após atualizar token
- ✅ Funcionalidade: Token externo em `dropbox_token.txt` para executável
- ✅ Funcionalidade: Abertura automática do site Dropbox ao atualizar token
- ✅ Correção: Dialogs executando na main thread (sem mais erros de window deleted)

### v1.2.0 (11/02/2026)
- ✅ Funcionalidade: Botão "🔑 Token" para atualização via interface
- ✅ Funcionalidade: Validação automática de token com API Dropbox
- ✅ Funcionalidade: Recompilação opcional após atualizar token
- ⚠️ Removido: Funcionalidade DOCX→PDF (gerava PDFs corrompidos)

### v1.1.0 (10/02/2026)
- ✅ Conversão JPG→PDF em 300 DPI
- ✅ Interface drag & drop funcional
- ✅ Compilação PyInstaller otimizada (25MB)

### v1.0.0 (09/02/2026)
- 🎉 Release inicial

---

## 🤝 Contribuindo

Contribuições são bem-vindas! Siga os passos:

1. **Fork** o projeto
2. **Clone** seu fork: `git clone https://github.com/seu-usuario/dropboxPDF_Tool.git`
3. **Crie uma branch**: `git checkout -b feature/nova-funcionalidade`
4. **Commit** suas mudanças: `git commit -m 'Add: nova funcionalidade'`
5. **Push**: `git push origin feature/nova-funcionalidade`
6. **Abra um Pull Request**

### Padrões de Commit

- `Add:` Nova funcionalidade
- `Fix:` Correção de bug
- `Update:` Atualização de código existente
- `Doc:` Atualização de documentação
- `Refactor:` Refatoração de código

---

## 📄 Licença

Este projeto está sob a licença **MIT**. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

---

## 👤 Autor

**Rafael Santos**  
📧 santos.rafaelgomes@gmail.com  
🔗 GitHub: [@AkiTEM](https://github.com/AkiTEM)

---

## 🙏 Agradecimentos

- [Dropbox SDK](https://github.com/dropbox/dropbox-sdk-python) - API oficial
- [TkinterDnD2](https://github.com/pmgagne/tkinterdnd2) - Drag & drop para Tkinter
- [Pillow](https://python-pillow.org/) - Processamento de imagens
- [PyInstaller](https://pyinstaller.org/) - Compilação de executáveis

---

<div align="center">

**⭐ Se este projeto foi útil, considere dar uma estrela!**

[![GitHub stars](https://img.shields.io/github/stars/AkiTEM/dropboxPDF_Tool?style=social)](https://github.com/AkiTEM/dropboxPDF_Tool/stargazers)

</div>
