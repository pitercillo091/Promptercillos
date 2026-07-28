@echo off
chcp 65001 >nul
setlocal enabledelayedexpansion

echo.
echo ╔══════════════════════════════════════════════════╗
echo ║     Promptercillos — Build Master Script        ║
echo ╚══════════════════════════════════════════════════╝
echo.

cd /d "%~dp0"

:: ──── Configuración ────────────────────────────────
set "APP_NAME=Promptercillos"
set "VERSION=1.0"
set "INNO_SETUP=C:\Program Files (x86)\Inno Setup 6\ISCC.exe"

:: Paso 1: Preparar assets
echo [1/5] Preparando assets...
if not exist "assets\bg_image.png" (
    echo   Convirtiendo imagen de fondo...
    python -c "from PIL import Image; img=Image.open('bzqsstULRXuYxu4v1ukb8g.jfif'); img.save('assets/bg_image.png')" 2>nul
    if errorlevel 1 (
        echo   [!] No se pudo convertir la imagen. Continuando sin fondo...
    ) else (
        echo   [OK] Imagen de fondo convertida.
    )
) else (
    echo   [OK] Assets listos.
)

:: Paso 2: Limpiar builds anteriores
echo [2/5] Limpiando builds anteriores...
if exist build rmdir /s /q build 2>nul
if exist dist  rmdir /s /q dist  2>nul
if exist installer\*.exe del /q installer\*.exe 2>nul
echo   [OK]

:: Paso 3: Instalar dependencias si faltan
echo [3/5] Verificando dependencias...
pip install customtkinter Pillow openai pyinstaller numpy --quiet 2>nul
echo   [OK]

:: Paso 4: Compilar .exe
echo [4/5] Compilando %APP_NAME%.exe (puede tardar 1-2 minutos)...
echo.
pyinstaller --onefile --noconsole ^
    --name "%APP_NAME%" ^
    --icon assets/icon.ico ^
    --add-data "assets/bg_image.png;assets" ^
    --add-data "bzqsstULRXuYxu4v1ukb8g.jfif;assets" ^
    --add-data "assets/icon.ico;assets" ^
    --collect-all customtkinter ^
    --hidden-import darkdetect ^
    --hidden-import PIL._tkinter_finder ^
    --hidden-import numpy ^
    --paths src ^
    main.py

if errorlevel 1 (
    echo.
    echo [ERROR] La compilacion fallo. Revisa los mensajes arriba.
    pause
    exit /b 1
)

echo.
echo   [OK] .exe compilado correctamente.

:: Paso 5: Generar instalador (si Inno Setup está instalado)
echo [5/5] Generando instalador...

if exist "%INNO_SETUP%" (
    echo   Inno Setup detectado. Generando instalador...
    "%INNO_SETUP%" "installer\setup.iss"
    if errorlevel 1 (
        echo   [!] El instalador fallo. Pero el .exe portable esta listo en dist\
    ) else (
        echo   [OK] Instalador generado.
    )
) else (
    echo   [i] Inno Setup no encontrado.
    echo   [i] Descargalo gratis: https://jrsoftware.org/isinfo.php
    echo   [i] O comparte directamente dist\%APP_NAME%.exe
)

:: ──── Resumen final ────────────────────────────────
echo.
echo ╔══════════════════════════════════════════════════╗
echo ║               BUILD COMPLETO                     ║
echo ╠══════════════════════════════════════════════════╣

if exist "dist\%APP_NAME%.exe" (
    for %%A in ("dist\%APP_NAME%.exe") do set "size=%%~zA"
    set /a "mb=!size!/1048576"
    echo ║  .exe portable:  dist\%APP_NAME%.exe  (!mb! MB)  ║
)

if exist "installer\*.exe" (
    for %%A in (installer\*.exe) do echo ║  Instalador:      installer\%%~nxA      ║
)

echo ╚══════════════════════════════════════════════════╝
echo.
echo   Para distribuir:
echo     Opcion A) Solo el .exe portable de dist\
echo     Opcion B) El instalador de installer\
echo     Opcion C) Comprime la carpeta dist\ y compartela
echo.

pause