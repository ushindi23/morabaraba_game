# Morabaraba APK Build Script for Windows PowerShell
# Usage: .\build_apk.ps1

Write-Host ""
Write-Host "╔════════════════════════════════════════════════════════════╗" -ForegroundColor Cyan
Write-Host "║         Morabaraba APK Builder for Android                 ║" -ForegroundColor Cyan
Write-Host "╚════════════════════════════════════════════════════════════╝" -ForegroundColor Cyan
Write-Host ""

# Check if buildozer is installed
try {
    $null = pip show buildozer 2>$null
} catch {
    Write-Host "❌ buildozer not found!" -ForegroundColor Red
    Write-Host ""
    Write-Host "Installing buildozer and cython..." -ForegroundColor Yellow
    pip install buildozer cython
    Write-Host "✅ Installation complete" -ForegroundColor Green
    Write-Host ""
}

# Check ANDROID_SDK_ROOT
if (-not $env:ANDROID_SDK_ROOT) {
    Write-Host "⚠️  ANDROID_SDK_ROOT not set" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "Please set your Android SDK path. Example:" -ForegroundColor Yellow
    Write-Host '$env:ANDROID_SDK_ROOT = "C:\Users\YourName\AppData\Local\Android\Sdk"' -ForegroundColor Cyan
    Write-Host ""
    Write-Host "Then run this script again." -ForegroundColor Yellow
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host "✅ Android SDK: $env:ANDROID_SDK_ROOT" -ForegroundColor Green
Write-Host ""

# Menu
function Show-Menu {
    Write-Host ""
    Write-Host "Choose build type:" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "  1) DEBUG APK (faster, for testing)" -ForegroundColor Green
    Write-Host "  2) RELEASE APK (slower, for distribution)" -ForegroundColor Green
    Write-Host "  3) CLEAN and DEBUG" -ForegroundColor Green
    Write-Host "  4) EXIT" -ForegroundColor Yellow
    Write-Host ""
    $choice = Read-Host "Enter your choice (1-4)"
    return $choice
}

# Build functions
function Build-DebugAPK {
    Write-Host ""
    Write-Host "🔨 Building DEBUG APK..." -ForegroundColor Cyan
    Write-Host "This may take 5-15 minutes on first run" -ForegroundColor Yellow
    Write-Host ""
    
    buildozer android debug
    
    if ($LASTEXITCODE -eq 0) {
        Write-Host ""
        Write-Host "✅ DEBUG APK built successfully!" -ForegroundColor Green
        Write-Host ""
        Write-Host "📁 APK Location: .\bin\morabaraba-1.0-debug.apk" -ForegroundColor Cyan
        Write-Host ""
        Install-Menu
    } else {
        Write-Host ""
        Write-Host "❌ Build failed!" -ForegroundColor Red
        Write-Host ""
        Write-Host "Troubleshooting:" -ForegroundColor Yellow
        Write-Host "  - Check buildozer.spec file" -ForegroundColor Gray
        Write-Host "  - Run: buildozer android clean" -ForegroundColor Gray
        Write-Host "  - Check ANDROID_SDK_ROOT is set correctly" -ForegroundColor Gray
        Write-Host ""
    }
}

function Build-ReleaseAPK {
    Write-Host ""
    Write-Host "🔨 Building RELEASE APK..." -ForegroundColor Cyan
    Write-Host "This may take 15-30 minutes" -ForegroundColor Yellow
    Write-Host ""
    
    buildozer android release
    
    if ($LASTEXITCODE -eq 0) {
        Write-Host ""
        Write-Host "✅ RELEASE APK built successfully!" -ForegroundColor Green
        Write-Host ""
        Write-Host "📁 APK Location: .\bin\morabaraba-1.0-release-unsigned.apk" -ForegroundColor Cyan
        Write-Host ""
    } else {
        Write-Host ""
        Write-Host "❌ Build failed!" -ForegroundColor Red
        Write-Host ""
    }
}

function Build-CleanDebug {
    Write-Host ""
    Write-Host "🧹 Cleaning build cache..." -ForegroundColor Cyan
    buildozer android clean
    Write-Host "✅ Cache cleaned" -ForegroundColor Green
    Write-Host ""
    Build-DebugAPK
}

function Install-Menu {
    Write-Host ""
    Write-Host "📱 Install on device?" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "  1) YES - Install APK on connected device" -ForegroundColor Green
    Write-Host "  2) NO - Exit" -ForegroundColor Yellow
    Write-Host ""
    $choice = Read-Host "Choose (1-2)"
    
    if ($choice -eq "1") {
        Install-APK
    }
}

function Install-APK {
    Write-Host ""
    Write-Host "Checking connected devices..." -ForegroundColor Cyan
    Write-Host ""
    adb devices
    Write-Host ""
    
    $confirm = Read-Host "Is your device shown above? (Y/N)"
    if ($confirm -ne "Y" -and $confirm -ne "y") {
        Write-Host "❌ No device selected. Exiting." -ForegroundColor Red
        return
    }
    
    Write-Host ""
    Write-Host "📲 Installing APK..." -ForegroundColor Cyan
    adb install -r .\bin\morabaraba-1.0-debug.apk
    
    if ($LASTEXITCODE -eq 0) {
        Write-Host ""
        Write-Host "✅ APK installed successfully!" -ForegroundColor Green
        Write-Host ""
        Write-Host "🎮 App is now installed. Find 'Morabaraba' in your app drawer." -ForegroundColor Cyan
        Write-Host ""
        
        $launch = Read-Host "Launch app now? (Y/N)"
        if ($launch -eq "Y" -or $launch -eq "y") {
            Write-Host ""
            Write-Host "Launching Morabaraba..." -ForegroundColor Cyan
            adb shell am start -n org.example.morabaraba/.MorabarabaApp
        }
    } else {
        Write-Host ""
        Write-Host "❌ Installation failed!" -ForegroundColor Red
        Write-Host ""
        Write-Host "Troubleshooting:" -ForegroundColor Yellow
        Write-Host "  - Check device is connected: adb devices" -ForegroundColor Gray
        Write-Host "  - Enable USB Debugging on your phone" -ForegroundColor Gray
        Write-Host "  - Settings > Developer Options > USB Debugging" -ForegroundColor Gray
        Write-Host ""
    }
}

# Main loop
while ($true) {
    $choice = Show-Menu
    
    switch ($choice) {
        "1" { Build-DebugAPK }
        "2" { Build-ReleaseAPK }
        "3" { Build-CleanDebug }
        "4" {
            Write-Host ""
            Write-Host "✅ Goodbye!" -ForegroundColor Green
            Write-Host ""
            exit 0
        }
        default {
            Write-Host "❌ Invalid choice. Please try again." -ForegroundColor Red
        }
    }
}
