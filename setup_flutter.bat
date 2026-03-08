@echo off
echo Vesto Flutter Kurulumu Baslatiliyor...
echo Winget sorunlu oldugu icin dogrudan indirme yapiyoruz.

powershell -ExecutionPolicy Bypass -File "install_flutter.ps1"

pause
