@echo off
echo Vesto Mobil Uygulamasi Baslatiliyor... 
echo ==========================================
cd /d "%~dp0\mobile" 

:: Flutter yolunu kontrol et
set FLUTTER_PATH=C:\src\flutter\bin\flutter.bat

where flutter >nul 2>&1
if %errorlevel% equ 0 (
    set FLUTTER_CMD=flutter
) else if exist "%FLUTTER_PATH%" (
    set FLUTTER_CMD="%FLUTTER_PATH%"
) else (
    echo [HATA] Flutter SDK bulunamadi. setup_flutter.bat calistirin.
    pause && exit /b
)

echo [INFO] Cihaz baglantisi kontrol ediliyor...
call %FLUTTER_CMD% devices

echo [INFO] Uygulama derleniyor... 
call %FLUTTER_CMD% run 

if %errorlevel% neq 0 (
    echo [HATA] Calistirma basarisiz. Baglantiyi kontrol edin.
    pause
)