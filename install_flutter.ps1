$ErrorActionPreference = "Stop"
Write-Host "Vesto Flutter Yukleyici" -ForegroundColor Cyan

$flutterUrl = "https://storage.googleapis.com/flutter_infra_release/releases/stable/windows/flutter_windows_3.19.0-stable.zip"
$destDir = "C:\src"
$zipPath = "$destDir\flutter.zip"
$extractPath = "$destDir\flutter"

if (!(Test-Path $destDir)) { New-Item -ItemType Directory -Path $destDir | Out-Null }

if (!(Test-Path $extractPath)) {
    Write-Host "[1/3] SDK indiriliyor..." -ForegroundColor Yellow
    Invoke-WebRequest -Uri $flutterUrl -OutFile $zipPath
    
    Write-Host "[2/3] Dosyalar cikartiliyor..." -ForegroundColor Yellow
    Expand-Archive -Path $zipPath -DestinationPath $destDir -Force
    Remove-Item $zipPath
}
else {
    Write-Host "[OK] Flutter zaten mevcut." -ForegroundColor Green
}

# PATH Kontrolü ve Ekleme
$flutterBin = "$extractPath\bin"
$currentPath = [Environment]::GetEnvironmentVariable("Path", "User")
if ($currentPath -notlike "*$flutterBin*") {
    [Environment]::SetEnvironmentVariable("Path", "$currentPath;$flutterBin", "User")
    Write-Host "[OK] PATH guncellendi. Lutfen bu terminali kapatin!" -ForegroundColor Green
}