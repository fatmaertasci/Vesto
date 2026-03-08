@echo off
setlocal enabledelayedexpansion
cd /d "%~dp0\backend"

echo Vesto Backend Kontrol Paneli
echo ==========================================

:: IPv4 Adresini Otomatik Tespit Et
for /f "tokens=2 delidm=:" %%a in ('ipconfig ^| findstr "IPv4"') do (
    set IP=%%a
    set IP=!IP: ^=!
)

python --version >nul 2>&1 || (echo [HATA] Python bulunamadi! && pause && exit /b)

if not exist "venv" (
    echo [INFO] Sanal ortam olusturuluyor...
    python -m venv venv 
)

call venv\Scripts\activate 
echo [INFO] Kutuphaneler kontrol ediliyor... 
pip install -r requirements.txt 

echo.
echo ==========================================
echo [BASARILI] Sunucu Baslatiliyor...
echo Local Erişim: http://127.0.0.1:8000
echo Mobil Erişim: http://!IP!:8000
echo ==========================================
echo.
uvicorn app.main:app --host 0.0.0.0 --reload 
pause