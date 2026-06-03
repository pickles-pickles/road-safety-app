$ErrorActionPreference = "Stop"

$defaultSdk = Join-Path $env:LOCALAPPDATA "Android\Sdk"
$sdk = if ($env:ANDROID_HOME) { $env:ANDROID_HOME } else { $defaultSdk }
$emulator = Join-Path $sdk "emulator\emulator.exe"

if (-not (Test-Path $emulator)) {
  Write-Host "Missing emulator.exe at: $emulator" -ForegroundColor Red
  Write-Host "Install Android Emulator from Android Studio SDK Tools, or set ANDROID_HOME to your Android SDK path."
  exit 1
}

& $emulator -list-avds
