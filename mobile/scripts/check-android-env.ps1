$ErrorActionPreference = "Stop"

$defaultSdk = Join-Path $env:LOCALAPPDATA "Android\Sdk"
$sdk = if ($env:ANDROID_HOME) { $env:ANDROID_HOME } else { $defaultSdk }

Write-Host "Android SDK check" -ForegroundColor Cyan
Write-Host "ANDROID_HOME: $sdk"

if (-not (Test-Path $sdk)) {
  Write-Host "Missing Android SDK directory." -ForegroundColor Red
  Write-Host "Install Android Studio, then install the SDK at: $defaultSdk"
  exit 1
}

$adb = Join-Path $sdk "platform-tools\adb.exe"
$emulator = Join-Path $sdk "emulator\emulator.exe"

if (-not (Test-Path $adb)) {
  Write-Host "Missing adb.exe at: $adb" -ForegroundColor Red
  Write-Host "Install Android SDK Platform-Tools from Android Studio."
  exit 1
}

if (-not (Test-Path $emulator)) {
  Write-Host "Missing emulator.exe at: $emulator" -ForegroundColor Red
  Write-Host "Install Android Emulator from Android Studio SDK Tools."
  exit 1
}

Write-Host ""
Write-Host "adb:" -ForegroundColor Green
& $adb version

Write-Host ""
Write-Host "Available emulators:" -ForegroundColor Green
$avds = & $emulator -list-avds
if (-not $avds) {
  Write-Host "No Android Virtual Devices found." -ForegroundColor Yellow
  Write-Host "Create one in Android Studio: Tools -> Device Manager -> Create Device."
  exit 1
}

$avds | ForEach-Object { Write-Host " - $_" }

Write-Host ""
Write-Host "Android emulator environment looks ready." -ForegroundColor Green
