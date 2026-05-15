# Morabaraba - Jeu Mobile Minimaliste

Une application mobile moderne du jeu traditionnel congolais **Morabaraba** (aussi appelé Trois en Ligne) créée en Python avec Kivy.

## Caractéristiques

✨ **Gameplay**
- Mode Joueur vs Joueur local
- Mode Joueur vs IA (3 niveaux de difficulté)
- 2 phases : Placement et Mouvement
- Détection automatique de la victoire
- Interface minimaliste et épurée

🎮 **IA Intelligente**
- **Facile** : Mouvements aléatoires avec blocage basique
- **Moyen** : Bloque les victoires, crée des menaces
- **Difficile** : Algorithme Minimax avec évaluation stratégique

📱 **Compatible**
- Windows, Mac, Linux (tests)
- Android (APK compilé avec Buildozer)
- iOS (avec framework Kivy iOS)

## Installation

### Prérequis
- Python 3.8+
- pip (gestionnaire de paquets Python)

### Étape 1 : Cloner/Télécharger le projet

```bash
git clone <repo-url>
cd morabaraba_game
# ou décompresser l'archive ZIP
```

### Étape 2 : Créer un environnement virtuel (recommandé)

```bash
python -m venv venv

# Activer l'environnement :
# Sur Windows :
venv\Scripts\activate
# Sur Mac/Linux :
source venv/bin/activate
```

### Étape 3 : Installer les dépendances

```bash
pip install -r requirements.txt
```

Si vous avez des problèmes avec Kivy sur Windows/Mac :

```bash
pip install kivy --no-binary kivy
```

## Lancement

### Sur le bureau

```bash
python main.py
```

L'application se lancera dans une fenêtre Kivy (600x750 pixels).

### Contrôles

**Placement Phase :**
- Cliquez sur une position vide pour y placer votre pion
- Chaque joueur place 3 pions

**Movement Phase :**
1. Cliquez sur votre pion pour le sélectionner (il sera surligné en jaune)
2. Les positions valides s'affichent en vert
3. Cliquez sur une position verte pour y déplacer votre pion
4. Cliquez à nouveau sur le pion sélectionné pour le désélectionner

**Boutons :**
- **Rejouer** : Recommencer une nouvelle partie
- **Menu** : Retourner à la sélection du mode de jeu

## Structure du Projet

```
morabaraba_game/
├── main.py              # Point d'entrée, interface Kivy
├── game_logic.py        # Logique du jeu et gestion des phases
├── board.py             # Représentation du plateau et adjacence
├── ai.py                # Logique IA avec 3 niveaux de difficulté
├── requirements.txt     # Dépendances Python
├── buildozer.spec       # Configuration pour compilation Android
├── README.md            # Ce fichier
├── ui/                  # (Optionnel pour extensions futures)
└── assets/              # (Optionnel pour images/sons)
```

### Description des fichiers

**board.py**
- Classe `Board` : gère l'état du plateau (9 positions)
- Matrice d'adjacence des connexions
- Validation des coups
- Détection des combinaisons gagnantes

**game_logic.py**
- Classe `GameLogic` : orchestration du jeu
- Gestion des phases (Placement/Mouvement)
- Gestion des tours
- Interface pour l'IA

**ai.py**
- Classe `AIPlayer` : 3 niveaux de difficulté
- Facile : mouvements aléatoires
- Moyen : heuristiques simples (bloquer, créer menaces)
- Difficile : algorithme Minimax avec élagage

**main.py**
- Classe `GameScreen` : interface principale
- Classe `BoardWidget` : rendu graphique du plateau
- Classe `MorabarabaApp` : application Kivy

## Règles du Jeu

### Phase de Placement
1. Joueur 1 (rouge) place un pion
2. Joueur 2 (bleu) place un pion
3. Continue jusqu'à ce que chaque joueur ait placé 3 pions

### Phase de Mouvement
1. À tour de rôle, les joueurs déplacent leurs pions
2. Les déplacements sont autorisés uniquement vers les positions adjacentes (reliées par une ligne)
3. Le joueur qui aligne 3 pions gagne
4. Les alignements possibles : horizontale, verticale, diagonale

### Détection d'Alignement
L'application détecte automatiquement ces 8 alignements gagnants :
```
0-1-2     3-4-5     6-7-8      (Horizontales)
0-3-6     1-4-7     2-5-8      (Verticales)
0-4-8     2-4-6                (Diagonales)
```

## Mode de Jeu

### Joueur vs Joueur
- 2 joueurs humains sur le même appareil
- Alternent les tours
- Idéal pour jouer avec un ami

### Joueur vs IA
- Vous jouez en tant que Joueur 1 (rouge)
- IA joue en tant que Joueur 2 (bleu)
- Sélectionnez le niveau de difficulté :
  - **Facile** : IA joue principalement aléatoirement
  - **Moyen** : IA bloque vos victoires et crée des menaces
  - **Difficile** : IA utilise Minimax pour une stratégie optimale

## Compilation pour Android

### Prérequis
- Java Development Kit (JDK) 8+
- Android SDK
- Buildozer
- Cython

### Installation de Buildozer

```bash
pip install buildozer cython
```

### Compiler l'APK

```bash
# Debug APK (plus rapide)
buildozer android debug

# Release APK (pour publication)
buildozer android release
```

L'APK compilé sera dans le dossier `bin/`.

### Installer sur un téléphone Android

```bash
# Debug
adb install -r bin/morabaraba-1.0-debug.apk

# Ou via Buildozer
buildozer android debug deploy run
```

### Dépannage de la compilation Android

**"Command failed: ./gradlew"**
```bash
buildozer android clean
buildozer android debug
```

**Problèmes de version Java**
- Utilisez JDK 8-11
- Vérifiez `buildozer.spec` : `android.api = 31`

**Manque de dépendances**
```bash
pip install --upgrade setuptools wheel
```

## API et Extensions

### Créer une IA personnalisée

Modifiez la méthode `get_best_move()` dans `ai.py` :

```python
def get_best_move(self, board, ai_player):
    # Votre logique personnalisée
    opponent = 3 - ai_player
    # ... votre implémentation
    return (from_pos, to_pos)
```

### Ajouter des thèmes ou des couleurs

Modifiez `BoardWidget._draw_pieces()` dans `main.py` :

```python
if player == 1:
    Color(1, 0, 0, 1)  # Rouge (modifier RGB)
elif player == 2:
    Color(0, 0, 1, 1)  # Bleu (modifier RGB)
```

### Ajouter des effets sonores

Utilisez le module `kivy.core.audio` :

```python
from kivy.core.audio import SoundLoader

# Dans _on_board_click
sound = SoundLoader.load('assets/move.wav')
sound.play()
```

## Dépannage

### "ModuleNotFoundError: No module named 'kivy'"
```bash
pip install kivy
# Ou pour une version stable
pip install kivy==2.3.0
```

### L'interface se scinde (split) sur mon écran
Kivy ajuste la taille automatiquement. Modifiez `Window.size` dans `main.py` :

```python
Window.size = (800, 1000)  # Pour écrans plus grands
```

### L'IA est trop lente
Réduisez `depth=4` dans `_minimax_move()` de `ai.py` :

```python
score = self._minimax(test_board, opponent, depth - 1, ...)
# Passez depth à 3 pour plus rapide, 5 pour plus difficile
```

### Problème de clic sur mobile Android
Les positions de clic sont en pixels écran. Vérifiez le rayon de détection :

```python
PIECE_RADIUS = 30  # Augmenter pour les petits écrans
```

## Performance

- ✅ Fonctionne fluide sur Android bas de gamme (API 21+)
- ✅ Consommation RAM minimale (~30-50 MB)
- ✅ Pas de connexion Internet requise
- ✅ Latence IA < 1s même sur "Difficile"

## Améliorations Futures

- 🎨 Thèmes et personnalisation
- 🔊 Effets sonores et musique
- 📊 Historique et statistiques
- 🌍 Multijoueur réseau (optionnel)
- 🎭 Animations de victoire améliorées
- 📱 Orientation landscape sur tablet

## Licence

Ce projet est fourni à titre éducatif.

## Auteur

Créé comme une version moderne du jeu traditionnel congolais.

---

**Besoin d'aide ?** Consultez la documentation Kivy : https://kivy.org/doc/stable/

**Bon jeu ! 🎮**
