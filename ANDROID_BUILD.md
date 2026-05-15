# Guide Complet Compilation APK Android

## Prérequis

Vous devez avoir installé :

### 1. Java Development Kit (JDK)
```bash
# Vérifier si Java est installé
java -version

# Si pas installé, installer JDK 11 (recommandé)
# Windows: Télécharger depuis https://www.oracle.com/java/technologies/javase-jdk11-downloads.html
# Ou utiliser Chocolatey:
choco install openjdk11
```

### 2. Android SDK
```bash
# Installer via Android Studio
# Ou via ligne de commande

# Sur Windows, utiliser le SDK manager d'Android Studio
# Menu: Tools → SDK Manager
# Installer:
#   - Android SDK Platform 31 (ou plus récent)
#   - Android SDK Tools
#   - Android SDK Build-tools
```

### 3. Python 3.8+ avec Cython
```bash
python --version  # Doit être 3.8+

# Installer buildozer et cython
pip install buildozer cython
```

### 4. Variables d'Environnement

**Sur Windows (important!) :**

```bash
# Définir ANDROID_SDK_ROOT
$env:ANDROID_SDK_ROOT = "C:\Users\YourUsername\AppData\Local\Android\Sdk"

# Vérifier que le dossier existe
Test-Path $env:ANDROID_SDK_ROOT
```

**Ajouter à PATH :**

Aller dans `Paramètres → Variables d'environnement système` :
- Ajouter `ANDROID_SDK_ROOT` pointant vers votre SDK Android
- Ajouter `%ANDROID_SDK_ROOT%\platform-tools` au PATH

**Vérifier :**
```bash
adb --version  # Doit afficher la version
```

## Étape 1 : Préparer le Projet

```bash
# Se placer dans le dossier du projet
cd /chemin/vers/morabaraba_game

# Vérifier la structure
dir
# Doit montrer : main.py, board.py, game_logic.py, ai.py, buildozer.spec, etc.

# Vérifier que le projet fonctionne sur desktop
python main.py
# Quitter l'application (Alt+F4 ou fermer la fenêtre)
```

## Étape 2 : Configurer buildozer.spec

Le fichier `buildozer.spec` est déjà configuré, mais vérifiez :

```bash
# Ouvrir buildozer.spec dans un éditeur
# Vérifier ces paramètres:

[app]
title = Morabaraba
package.name = morabaraba
package.domain = org.example
version = 1.0

[app:android]
android.api = 31
android.minapi = 21
android.archs = arm64-v8a,armeabi-v7a
android.gradle_dependencies = com.google.android.material:material:1.3.0

# Sauvegarder si modifications
```

## Étape 3 : Compiler l'APK (Méthode Recommandée)

### Option A : Debug APK (Plus Rapide - 5-15 minutes)

Idéal pour tester sur votre téléphone :

```bash
# Nettoyage avant compilation (recommandé pour la première fois)
buildozer android clean

# Compiler
buildozer android debug

# Attendre la compilation...
# Messages attendus:
# [100%] Linking libpymodules.so
# [100%] Packaging the application
# build/outputs/apk/debug/morabaraba-debug.apk
```

**L'APK est créé ici :**
```
.\bin\morabaraba-1.0-debug.apk
```

### Option B : Release APK (Plus Lent - 15-30 minutes)

Pour distribuer sur Google Play Store :

```bash
buildozer android release

# L'APK est créé ici :
# .\bin\morabaraba-1.0-release-unsigned.apk
```

## Étape 4 : Installer sur Téléphone Android

### Prérequis Téléphone

1. **Activer le Mode Développeur** sur votre téléphone :
   - Paramètres → À propos du téléphone
   - Appuyer 7 fois sur "Numéro de build"
   - Revenir à Paramètres → Options pour développeurs
   - Activer "Débogage USB"

2. **Connecter le téléphone par USB** à l'ordinateur

### Installer l'APK

```bash
# Vérifier que le téléphone est connecté
adb devices
# Output devrait afficher:
# List of attached devices
# 1A2B3C4D5F6G    device

# Installer l'APK debug
adb install -r bin/morabaraba-1.0-debug.apk

# Attendre "Success" (1-2 minutes)

# Lancer l'app
adb shell am start -n org.example.morabaraba/.MorabarabaApp

# Ou cliquer sur l'app dans le menu du téléphone
```

### Désinstaller

```bash
adb uninstall org.example.morabaraba
```

## Étape 5 : Troubleshooting Compilation

### Erreur : "Could not find android.jar"

```bash
# Vérifier que l'Android SDK est installé
Test-Path $env:ANDROID_SDK_ROOT\platforms\android-31

# Si absent, utiliser Android Studio pour installer API 31
# Tools → SDK Manager → SDK Platforms → API 31
```

### Erreur : "Gradle build failed"

```bash
# Solution 1 : Nettoyer le cache
buildozer android clean

# Solution 2 : Augmenter la RAM Gradle
# Éditer buildozer.spec et ajouter:
# android.gradle_options = org.gradle.jvmargs = -Xmx4096m

# Solution 3 : Réessayer
buildozer android debug
```

### Erreur : "ANDROID_SDK_ROOT not found"

```bash
# Vérifier la variable d'environnement
echo $env:ANDROID_SDK_ROOT

# Vérifier que le chemin est correct
# Il devrait être quelque chose comme:
# C:\Users\YourUsername\AppData\Local\Android\Sdk

# Si vide, le définir:
$env:ANDROID_SDK_ROOT = "C:\Users\YourUsername\AppData\Local\Android\Sdk"

# Et réessayer la compilation
buildozer android debug
```

### APK ne s'installe pas

```bash
# Vérifier la version d'ADB
adb version

# Désinstaller l'ancienne version
adb uninstall org.example.morabaraba

# Installer avec overwrite
adb install -r bin/morabaraba-1.0-debug.apk

# Si toujours pas : vérifier la compatibilité API
# L'APK est compilé pour API 31
# Votre téléphone doit être API 21+ (Android 5.0+)
```

## Étape 6 : Tester sur le Téléphone

Une fois installée :

1. **Ouvrir l'app** depuis le menu Launcher
2. **Tester le gameplay** :
   - Sélectionner "Joueur vs Joueur"
   - Placer 3 pions par joueur
   - Tester les mouvements
   - Vérifier que les clics fonctionnent
3. **Tester l'IA** :
   - Sélectionner "Joueur vs IA"
   - Tester chaque niveau
   - Vérifier que l'IA répond en < 2s
4. **Tester les boutons** :
   - Bouton "Rejouer"
   - Bouton "Menu"

## Optimisations pour Mobile

Si l'app est lente sur votre téléphone, modifier `buildozer.spec` :

```ini
# Réduire la taille APK
android.gradle_dependencies = com.google.android.material:material:1.3.0

# Réduire les ressources incluses
source.exclude_exts = spec,pyo,pyc,po,pot,mo,cfg,cfg~,log,sqlite,sqlite3,zip

# Optimiser la compilation
p4a.source_dir = 
```

## Distribution Google Play Store

Une fois testé sur le téléphone :

```bash
# 1. Compiler Release APK
buildozer android release

# 2. Signer l'APK (créer une clé)
# jarsigner -verbose -sigalg SHA1withRSA -digestalg SHA1 \
#   -keystore my-release-key.keystore \
#   bin/morabaraba-1.0-release-unsigned.apk alias_name

# 3. Zipalign l'APK
# zipalign -v 4 bin/morabaraba-1.0-release-unsigned.apk morabaraba.apk

# 4. Upload sur Google Play Console (account Google Play Developer)
```

## Commandes Utiles

```bash
# Voir les logs en temps réel
adb logcat

# Afficher les logs de votre app
adb logcat | grep python

# Redémarrer l'app
adb shell am force-stop org.example.morabaraba
adb shell am start -n org.example.morabaraba/.MorabarabaApp

# Capturer un screenshot
adb shell screencap -p /sdcard/screenshot.png
adb pull /sdcard/screenshot.png

# Lister les apps installées
adb shell pm list packages | findstr morabaraba

# Vérifier l'espace disque du téléphone
adb shell df
```

## Taille APK Attendue

- **Debug APK** : 50-100 MB
- **Release APK** : 40-80 MB

(Kivy et Python embarqués = taille importante)

## Temps de Compilation

- **Première compilation** : 20-30 minutes (télécharge SDKs)
- **Compilations suivantes** : 5-15 minutes

## Résumé Rapide

```bash
# 1. Vérifier les prérequis
java -version
adb version
python --version

# 2. Préparer l'environnement
$env:ANDROID_SDK_ROOT = "C:\chemin\vers\Android\Sdk"

# 3. Compiler
buildozer android clean
buildozer android debug

# 4. Installer
adb devices
adb install -r bin/morabaraba-1.0-debug.apk

# 5. Tester
# Ouvrir l'app sur le téléphone et jouer!
```

---

**Questions ?** Consultez :
- https://buildozer.readthedocs.io/
- https://kivy.org/doc/stable/guide/android.html
