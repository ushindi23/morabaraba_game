# 🚀 Compilation APK Rapide - 5 Étapes

## ⚡ Version Ultra-Rapide (3 minutes de setup)

### 1️⃣ Installer les Outils (une seule fois)

Ouvrir PowerShell **en tant qu'administrateur** :

```powershell
# Installer buildozer
pip install buildozer cython

# Vérifier Java
java -version

# Vérifier Android SDK
$env:ANDROID_SDK_ROOT
```

Si `$env:ANDROID_SDK_ROOT` est vide, voir **Étape 2**.

### 2️⃣ Configurer Android SDK (une seule fois)

```powershell
# Trouver le chemin du SDK
$sdk_path = Get-ChildItem -Path "$env:LOCALAPPDATA\Android\Sdk" | Select-Object FullName

# Définir la variable
$env:ANDROID_SDK_ROOT = $sdk_path

# Vérifier
Test-Path $env:ANDROID_SDK_ROOT
# Doit afficher: True
```

### 3️⃣ Compiler l'APK

```powershell
# Aller dans le dossier du jeu
cd /chemin/vers/morabaraba_game

# Lancer le script de compilation
.\build_apk.ps1
```

Ou utiliser le batch :

```cmd
build_apk.bat
```

Le script vous posera des questions simples. Sélectionnez **"1) DEBUG APK"**.

### 4️⃣ Attendre (5-15 minutes)

```
🔨 Building DEBUG APK...
Downloading Gradle...
Downloading NDK...
Building application...
[100%] Packaging APK...
✅ APK built successfully!
```

### 5️⃣ Installer sur Téléphone

1. **Connecter le téléphone par USB**
2. **Activer le débogage USB** :
   - Paramètres → À propos → Numéro de build (7 taps)
   - Revenir → Options pour développeurs → Débogage USB (ON)
3. **Lancer l'installation** :

```powershell
adb devices  # Vérifier que le téléphone s'affiche
adb install -r bin\morabaraba-1.0-debug.apk
```

Attendre ~30s → **"Success"** ✅

6️⃣ **Jouer !**

L'app apparaîtra dans le launcher du téléphone.

---

## 🆘 Problèmes Courants

### ❌ "ANDROID_SDK_ROOT not found"

```powershell
# Vérifier l'existence du SDK
Get-ChildItem -Path "$env:LOCALAPPDATA\Android\Sdk"

# Si vide : installer depuis Android Studio
# https://developer.android.com/studio

# Ensuite configurer :
$env:ANDROID_SDK_ROOT = "C:\Users\YourName\AppData\Local\Android\Sdk"
```

### ❌ "adb not found"

```powershell
# Le SDK n'est pas dans le PATH
# Ajouter manuellement :
$env:PATH += ";$env:ANDROID_SDK_ROOT\platform-tools"

# Vérifier
adb version
```

### ❌ "Gradle build failed"

```powershell
# Nettoyer et recompiler
buildozer android clean
.\build_apk.ps1
# Choisir option "3) CLEAN and DEBUG"
```

### ❌ "Installation failed"

```powershell
# Vérifier l'appareil
adb devices
# Doit afficher la liste avec votre téléphone

# Si liste vide :
# - Réactiver USB Debugging (éteindre/allumer)
# - Accepter la popup "Trust this computer"
# - Relancer: adb kill-server && adb start-server
```

---

## 📊 Temps Attendus

| Étape | Temps |
|-------|-------|
| Installation outils | 5 min |
| Première compilation | 20-30 min |
| Compilations suivantes | 5-15 min |
| Installation sur téléphone | 30 sec |
| **Total initial** | **50 min** |

---

## 🎯 Raccourcis

**Windows Batch :**
```cmd
# Double-cliquer sur build_apk.bat
build_apk.bat
```

**PowerShell :**
```powershell
.\build_apk.ps1
```

**Ligne de commande directe :**
```bash
buildozer android debug
adb install -r bin\morabaraba-1.0-debug.apk
```

---

## ✅ Checklist Avant Compilation

- [ ] Java JDK installé (`java -version` fonctionne)
- [ ] Android SDK installé (dans `$env:LOCALAPPDATA\Android\Sdk`)
- [ ] `$env:ANDROID_SDK_ROOT` défini et correct
- [ ] `adb` accessible (`adb version` fonctionne)
- [ ] `buildozer` installé (`buildozer --version` fonctionne)
- [ ] Fichier `buildozer.spec` présent
- [ ] Python 3.8+ (`python --version`)

---

## 📱 Sur le Téléphone

Une fois l'APK installée :

1. Rechercher **"Morabaraba"** dans le launcher
2. Lancer l'app
3. Choisir mode de jeu
4. **Jouer ! 🎮**

---

**Besoin d'aide détaillée ?** Voir `ANDROID_BUILD.md`
