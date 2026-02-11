#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Build Seguro - Não remove arquivos em uso
"""

import subprocess
import sys
from pathlib import Path

def run(cmd):
    """Executa comando"""
    print(f"→ {cmd}")
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"❌ Erro:\n{result.stderr}")
        sys.exit(1)

print("=" * 60)
print("  BUILD SEGURO - Dropbox PDF Tool")
print("=" * 60)

# Instalar dependências
print("\n[1/3] Instalando dependências...")
run("pip install -r requirements.txt")
print("✅ Dependências instaladas")

# Limpar build e specs (não toca em dist/)
print("\n[2/3] Limpando temporários...")
import shutil
if Path('build').exists():
    shutil.rmtree('build')
    print("  🗑️  build/")
for spec in Path('.').glob('*.spec'):
    spec.unlink()
    print(f"  🗑️  {spec.name}")
print("✅ Limpeza OK")

# Compilar
print("\n[3/3] Compilando...")
run("pyinstaller --onefile --windowed --name=DropboxPDF_Tool "
    "--hidden-import=tkinterdnd2 --hidden-import=PIL "
    "--hidden-import=PIL._imagingtk --hidden-import=PIL._tkinter_finder "
    "--collect-all=tkinterdnd2 app.py")

print("\n✅ COMPILADO!")
exe_path = Path('dist/DropboxPDF_Tool.exe')
if exe_path.exists():
    size_mb = exe_path.stat().st_size / (1024*1024)
    print(f"📦 {exe_path} ({size_mb:.1f} MB)")
