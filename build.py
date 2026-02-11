#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Script automatizado de build para DropboxPDF Tool
"""

import os
import sys
import shutil
import subprocess
import time
from pathlib import Path


def print_header(message):
    """Imprime cabeçalho formatado"""
    print("\n" + "=" * 60)
    print(f"  {message}")
    print("=" * 60 + "\n")


def run_command(command, error_message):
    """Executa comando e verifica erros"""
    print(f"→ Executando: {command}")
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    
    if result.returncode != 0:
        print(f"\n❌ ERRO: {error_message}")
        print(result.stderr)
        sys.exit(1)
    
    if result.stdout:
        print(result.stdout)
    
    return result


def main():
    """Função principal de build"""
    
    print_header("Dropbox PDF Tool - Build Automático")
    
    # Verificar Python
    print("[1/6] Verificando Python...")
    python_version = sys.version.split()[0]
    print(f"✅ Python {python_version} detectado")
    
    # Atualizar pip
    print("\n[2/6] Atualizando pip...")
    run_command(
        "python -m pip install --upgrade pip",
        "Falha ao atualizar pip"
    )
    print("✅ pip atualizado")
    
    # Instalar wrapt
    print("\n[3/6] Instalando wrapt (fix pip_system_certs)...")
    run_command(
        "pip install wrapt",
        "Falha ao instalar wrapt"
    )
    print("✅ wrapt instalado")
    
    # Instalar dependências
    print("\n[4/6] Instalando dependências...")
    run_command(
        "pip install -r requirements.txt",
        "Falha ao instalar dependências"
    )
    print("✅ Dependências instaladas")
    
    # Limpar builds anteriores
    print("\n[5/6] Limpando builds anteriores...")
    folders_to_clean = ['dist', 'build', '__pycache__']
    for folder in folders_to_clean:
        if Path(folder).exists():
            try:
                shutil.rmtree(folder)
                print(f"  🗑️  Removido: {folder}/")
            except PermissionError:
                print(f"  ⚠️  {folder}/ em uso - renomeando arquivo antigo...")
                # Renomear exe antigo se estiver em uso
                if folder == 'dist':
                    old_exe = Path('dist/DropboxPDF_Tool.exe')
                    if old_exe.exists():
                        backup_name = f'DropboxPDF_Tool_old_{int(time.time())}.exe'
                        old_exe.rename(f'dist/{backup_name}')
                        print(f"  📦 Backup: dist/{backup_name}")
    
    # Remover specs
    for spec_file in Path('.').glob('*.spec'):
        try:
            spec_file.unlink()
            print(f"  🗑️  Removido: {spec_file}")
        except:
            pass
    
    print("✅ Limpeza concluída")
    
    # Compilar com PyInstaller
    print("\n[6/6] Compilando aplicação com PyInstaller...")
    print("⏳ Isso pode levar alguns minutos...")
    
    pyinstaller_cmd = [
        "pyinstaller",
        "--onefile",
        "--windowed",
        "--name=DropboxPDF_Tool",
        "--hidden-import=tkinterdnd2",
        "--hidden-import=PIL",
        "--hidden-import=PIL._imagingtk",
        "--hidden-import=PIL._tkinter_finder",
        "--collect-all=tkinterdnd2",
        "--clean",
        "app.py"
    ]
    
    run_command(
        " ".join(pyinstaller_cmd),
        "Falha na compilação"
    )
    print("✅ Compilação concluída")
    
    # Limpar temporários
    print("\nLimpando arquivos temporários...")
    if Path('build').exists():
        shutil.rmtree('build')
    for spec_file in Path('.').glob('*.spec'):
        spec_file.unlink()
    print("✅ Limpeza final concluída")
    
    # Verificar resultado
    exe_path = Path('dist/DropboxPDF_Tool.exe')
    if exe_path.exists():
        size_mb = exe_path.stat().st_size / (1024 * 1024)
        
        print_header("BUILD CONCLUÍDO COM SUCESSO!")
        print(f"📦 Executável: {exe_path}")
        print(f"📊 Tamanho: {size_mb:.2f} MB")
        print("\n✅ Pronto para distribuição!")
        print("\n💡 Para testar, execute:")
        print(f"   cd dist")
        print(f"   DropboxPDF_Tool.exe")
        
    else:
        print("\n❌ ERRO: Executável não foi criado!")
        sys.exit(1)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Build cancelado pelo usuário")
        sys.exit(1)
    except Exception as e:
        print(f"\n\n❌ ERRO INESPERADO: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
