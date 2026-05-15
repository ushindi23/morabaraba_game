@echo off
REM Morabaraba APK Build Script for Windows
REM This script automates the APK compilation process

setlocal enabledelayedexpansion

echo.
echo ╔════════════════════════════════════════════════════════════╗
echo ║         Morabaraba APK Builder for Android                 ║
echo ╚════════════════════════════════════════════════════════════╝
echo.

REM Check if buildozer is installed
python -m pip show buildozer >nul 2>&1
if errorlevel 1 (
    echo ❌ buildozer not found!
    echo.
    echo Installing buildozer and cython...
    pip install buildozer cython
    echo ✅ Installation complete
    echo.
)

REM Check if ANDROID_SDK_ROOT is set
if "%ANDROID_SDK_ROOT%"=="" (
    echo ⚠️  ANDROID_SDK_ROOT not set
    echo.
    echo Please set ANDROID_SDK_ROOT to your Android SDK path:
    echo   Example: C:\Users\YourName\AppData\Local\Android\Sdk
    echo.
    echo Run this command in PowerShell or set it manually:
    echo   $env:ANDROID_SDK_ROOT = "C:\path\to\Android\Sdk"
    echo.
    goto :end_error
)

REM Check if adb is available
adb version >nul 2>&1
if errorlevel 1 (
    echo ⚠️  adb not found in PATH
    echo.
    echo Make sure Android SDK platform-tools are in your PATH
    echo Path should include: %ANDROID_SDK_ROOT%\platform-tools
    echo.
)

echo ✅ Environment check passed
echo.

REM Menu
:menu
echo.
echo Choose build type:
echo.
echo  1) DEBUG APK (faster, for testing)
echo  2) RELEASE APK (slower, for distribution)
echo  3) CLEAN and DEBUG
echo  4) EXIT
echo.
set /p choice="Enter your choice (1-4): "

if "%choice%"=="1" goto debug_build
if "%choice%"=="2" goto release_build
if "%choice%"=="3" goto clean_build
if "%choice%"=="4" goto end_success
echo Invalid choice
goto menu

:clean_build
echo.
echo 🧹 Cleaning build cache...
buildozer android clean
echo ✅ Cache cleaned
echo.
goto debug_build

:debug_build
echo.
echo 🔨 Building DEBUG APK...
echo This may take 5-15 minutes on first run
echo.
buildozer android debug

if errorlevel 1 (
    echo.
    echo ❌ Build failed!
    echo.
    echo Troubleshooting:
    echo  - Check buildozer.spec file
    echo  - Run "buildozer android clean" and retry
    echo  - Check ANDROID_SDK_ROOT is correctly set
    echo.
    goto menu
)

echo.
echo ✅ DEBUG APK built successfully!
echo.
echo APK Location: .\bin\morabaraba-1.0-debug.apk
echo.
goto install_menu

:release_build
echo.
echo 🔨 Building RELEASE APK...
echo This may take 15-30 minutes
echo.
buildozer android release

if errorlevel 1 (
    echo.
    echo ❌ Build failed!
    echo.
    goto menu
)

echo.
echo ✅ RELEASE APK built successfully!
echo.
echo APK Location: .\bin\morabaraba-1.0-release-unsigned.apk
echo.
goto end_success

:install_menu
echo.
echo 📱 Install on device?
echo.
echo  1) YES - Install APK on connected device
echo  2) NO - Just exit
echo.
set /p install_choice="Choose (1-2): "

if "%install_choice%"=="1" goto install_apk
if "%install_choice%"=="2" goto end_success
goto install_menu

:install_apk
echo.
echo Checking connected devices...
adb devices

echo.
set /p confirm="Is your device shown above? (Y/N): "
if /i not "%confirm%"=="Y" goto end_error

echo.
echo 📲 Installing APK...
adb install -r bin\morabaraba-1.0-debug.apk

if errorlevel 1 (
    echo.
    echo ❌ Installation failed!
    echo.
    echo Troubleshooting:
    echo  - Check device is connected with "adb devices"
    echo  - Enable USB Debugging on your phone (Settings > Developer Options)
    echo  - Try: adb shell pm list packages
    echo.
    goto end_error
)

echo.
echo ✅ APK installed successfully!
echo.
echo 🎮 App is now installed. Find "Morabaraba" in your app drawer.
echo.
set /p launch="Launch app now? (Y/N): "
if /i "%launch%"=="Y" (
    echo Launching Morabaraba...
    adb shell am start -n org.example.morabaraba/.MorabarabaApp
)

goto end_success

:end_success
echo.
echo ✅ Done!
echo.
pause
exit /b 0

:end_error
echo.
echo ❌ Error occurred. Exiting.
echo.
pause
exit /b 1
