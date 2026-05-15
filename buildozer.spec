[app]

# (str) Title of your application
title = Morabaraba

# (str) Package name
package.name = morabaraba

# (str) Package domain (needed for android/ios packaging)
package.domain = org.morabaraba

# (source.dir) Source directory (where the main.py is)
source.dir = .

# (list) Source inclusions (let empty to include all the files)
source.include_exts = py,png,jpg,kv,atlas

# (list) List of directory to exclude (let empty to not exclude anything)
source.exclude_dirs = tests, bin, build, dist

# (str) Application versioning (method 1)
version = 1.0

# (list) Application requirements
# comma separated e.g. requirements = sqlite3,kivy
requirements = python3,kivy,cython

# (str) Supported orientation (landscape, sensorLandscape, portrait or sensorPortrait)
orientation = portrait

# (bool) Indicate if the application is fullscreen or not
fullscreen = 1

# (list) Permissions
#android.permissions = INTERNET

# (int) Target Android API, should be as high as possible.
android.api = 33

# (int) Minimum API your APK will support.
android.minapi = 21

# (str) The Android arch to build for, choices: armeabi-v7a, arm64-v8a, x86, x86_64
android.archs = arm64-v8a,armeabi-v7a

# (bool) Indicate that the application uses Internet
android.uses_internet = False

# (str) Android logcat filters
android.logcat_filters = *:S python:D

[buildozer]

# (int) Log level (0 = error only, 1 = info, 2 = debug (with command output))
log_level = 2

# (int) Display warning upon buildozer.spec read
warn_on_root = 1

# (str) Path to build directory (if empty, builds in the current directory)
build_dir = ./build

# (str) Path to build output (i.e. where the built files go)
bin_dir = ./dist


# Android features
# (.xml) Add permissions here
#android.permissions = INTERNET

# (list) Add Java classes here
#android.add_src =

# (list) Pattern to whitelist for the whole project
#android.whitelist = lib-dynload/termios.so

# (str) Path to a custom whitelist file
#android.whitelist = ./whitelist.txt

# (bool) Disable the automatic generation of the whitelist. Mutually
# exclusive with android.whitelist
#android.disable_whitelist = True

# (str) Path to a custom blacklist file
#android.blacklist = ./blacklist.txt

# (list) Add Java packages (java.lang.* is included automatically)
#android.add_src =

#
# iOS specific
#

# (bool) Indicate if the application should be fullscreen or not
ios.fullscreen = True

# (str) Path to a custom whitelist file (json format)
#ios.whitelist = ./whitelist.json

# (bool) Disable the automatic generation of the whitelist.
#ios.disable_whitelist = True

# (bool) Indicate if the app needs the notification permission
#ios.requires_notification_permission = False

#
# (int) log level (0 = error only, 1 = info, 2 = debug (default))
#
log_level = 2

# (int) display warning upon buildozer start
warn_on_root = 1

# (str) Path to build artifact storage, absolute or relative to spec file
# build_dir = ./.buildozer

# (str) Path to build output (i.e. .apk, .aab, .ipa) storage
# bin_dir = ./bin

#
# Gradle
#

# (bool) Enable the Android Gradle build backend
android.gradle_build = True

# (str) android.gradle_options = org.gradle.jvmargs = -Xmx4096m
#android.gradle_options =

#
# (list) Pattern to whitelist for the whole project
#
#android.gradle_options = org.gradle.jvmargs=-Xmx4096m

# (bool) Copy support libs to libs directory
#android.copy_libs = 1

# (bool) Enable AndroidX support
android.enable_androidx = True

# (int) Android API to target
#android.target_api = 31

#
# You MUST define the value of android.gradle_dependencies. For example
# android.gradle_dependencies = com.google.android.material:material:1.1.0

android.gradle_dependencies = com.google.android.material:material:1.3.0,androidx.appcompat:appcompat:1.3.0

# (str) Android logcat filters to use
#android.logcat_filters = *:S python:D

# (bool) Copy library instead of making a libpymodules.so
#android.copy_libs = 1

# (str) The Android arch to build for, choices: armeabi-v7a, arm64-v8a, x86, x86_64
#android.archs = arm64-v8a

[buildozer]

# (int) log level (0 = error only, 1 = info, 2 = debug (default))
log_level = 2

# (int) display warning upon buildozer start
warn_on_root = 1

# (str) Path to build artifact storage, absolute or relative to spec file
# build_dir = ./.buildozer

# (str) Path to build output (i.e. .apk, .aab, .ipa) storage
# bin_dir = ./bin
