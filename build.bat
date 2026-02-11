@echo off
echo ============================================
echo  Dropbox PDF Tool - Script de Build
echo ============================================
echo.

REM Verificar se Python está instalado
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERRO] Python nao encontrado! Instale Python 3.8+ primeiro.
    pause
    exit /b 1
)

echo [1/5] Atualizando pip...
python -m pip install --upgrade pip

echo.
echo [2/5] Instalando wrapt (fix pip_system_certs)...
pip install wrapt

echo.
echo [3/5] Instalando dependencias...
pip install -r requirements.txt
if errorlevel 1 (
    echo [ERRO] Falha ao instalar dependencias!
    pause
    exit /b 1
)

echo.
echo [4/5] Limpando builds anteriores...
if exist "dist" rmdir /s /q dist
if exist "build" rmdir /s /q build
if exist "*.spec" del /q *.spec

echo.
echo [5/5] Compilando aplicacao com PyInstaller...
pyinstaller --onefile ^
            --windowed ^
            --name="DropboxPDF_Tool" ^
            --hidden-import=tkinterdnd2 ^
            --hidden-import=PIL ^
            --hidden-import=PIL._imagingtk ^
            --hidden-import=PIL._tkinter_finder ^
            --collect-all tkinterdnd2 ^
            app.py

if errorlevel 1 (
    echo [ERRO] Falha na compilacao!
    pause
    exit /b 1
)

echo.
echo Limpando arquivos temporarios...
if exist "build" rmdir /s /q build
if exist "*.spec" del /q *.spec

echo.
echo ============================================
echo  BUILD CONCLUIDO COM SUCESSO!
echo ============================================
echo.
echo Executavel criado em: dist\DropboxPDF_Tool.exe
echo.

REM Mostrar tamanho do executável
for %%A in (dist\DropboxPDF_Tool.exe) do (
    set size=%%~zA
    set /a sizeMB=%%~zA/1024/1024
)
echo Tamanho: %sizeMB% MB

echo.
echo Pressione qualquer tecla para abrir a pasta dist...
pause >nul
explorer dist

exit /b 0
