# Morabaraba - Troubleshooting et Tests

## Installation Checker

Vérifiez que tout fonctionne :

```bash
# Vérifier Python
python --version  # Doit être 3.8+

# Vérifier l'environnement virtuel est activé
pip list | grep kivy  # Doit montrer kivy installé

# Test rapide
python -c "from board import Board; b = Board(); print('OK - Board works')"
python -c "from game_logic import GameLogic; print('OK - GameLogic works')"
python -c "from ai import AIPlayer; print('OK - AI works')"
```

## Problèmes Courants

### 1. **Erreur: ModuleNotFoundError: No module named 'kivy'**

**Symptôme:**
```
ModuleNotFoundError: No module named 'kivy'
```

**Solutions:**

```bash
# Vérifier que venv est activé
# Windows : venv\Scripts\activate
# Mac/Linux : source venv/bin/activate

# Réinstaller Kivy
pip uninstall kivy -y
pip install kivy==2.3.0

# Ou compilation depuis source (si problèmes de binaires)
pip install kivy --no-binary kivy
```

### 2. **Erreur: ImportError lors du lancement**

**Symptôme:**
```
ImportError: cannot import name 'GamePhase'
```

**Cause:** Les fichiers Python ne sont pas au bon endroit

**Solution:**
```bash
# Vérifier la structure
ls -la
# Doit montrer : board.py, game_logic.py, ai.py, main.py, etc.

# Relancer depuis le bon dossier
cd /chemin/vers/morabaraba_game
python main.py
```

### 3. **Fenêtre Kivy ne s'ouvre pas**

**Symptôme:** Aucune fenêtre n'apparaît après `python main.py`

**Solutions:**

```bash
# Test simple Kivy
python -c "from kivy.app import App; App().run()"
# Doit ouvrir une fenêtre vide

# Sur Windows, essayer:
python main.py --verbose

# Sur Mac (M1/M2), utiliser architecture native
arch -arm64 python main.py
```

### 4. **Clics ne fonctionnent pas sur Android**

**Cause:** Les coordonnées tactiles ne correspondent pas au rendu

**Solution:** Augmenter la zone de détection

```python
# Dans main.py, BoardWidget.on_touch_down()
if dist <= self.PIECE_RADIUS + 15:  # Augmenter de 10 à 15-20
```

### 5. **IA prend trop de temps**

**Symptôme:** Attendre 5+ secondes pour un coup IA

**Solution:** Réduire la profondeur du minimax

```python
# Dans main.py, GameScreen._execute_ai_move()
move = self.game_logic._minimax_move(board, ai_player, depth=3)
# Réduire de 4 à 3
```

### 6. **Affichage pixelisé ou flou sur mobile**

**Cause:** Les dimensions du widget ne correspondent pas à la résolution

**Solution:** Adapter les positions du plateau

```python
# Dans BoardWidget
# Réduire PIECE_RADIUS si positions se chevauchent
PIECE_RADIUS = 18  # Au lieu de 20

# Ou augmenter les espaces entre positions
POSITIONS = [
    (60, 470),   # Augmenter espacements
    ...
]
```

### 7. **Problème de compilation Android**

#### Erreur: "Could not find android.jar"

```bash
buildozer android clean
buildozer android debug

# Si persiste, vérifier buildozer.spec
# android.api doit correspondre à votre Android SDK installé
# android.api = 31 (vérifier que API 31 est installé)
```

#### Erreur: "Gradle build failed"

```bash
# Supprimer cache de build
rm -rf .buildozer/

# Nettoyer Gradle
buildozer android clean

# Recompiler
buildozer android debug
```

#### APK ne s'installe pas

```bash
# Vérifier version
adb --version

# Désinstaller ancienne version
adb uninstall org.example.morabaraba

# Installer avec overwrite
adb install -r bin/morabaraba-1.0-debug.apk
```

## Tests Unitaires Manuels

### Test 1: Board Basic

```python
from board import Board

b = Board()
print("Test 1.1: Position empty")
assert b.is_position_empty(0) == True
assert b.is_position_empty(4) == True

print("Test 1.2: Place piece")
assert b.place_piece(0, 1) == True
assert b.positions[0] == 1
assert b.is_position_empty(0) == False

print("Test 1.3: Invalid move (not adjacent)")
b.place_piece(2, 1)  # Place au coin opposé
assert b.is_valid_move(0, 2) == False  # 0 et 2 ne sont pas adjacents

print("Test 1.4: Valid move (adjacent)")
b.place_piece(1, 2)  # Place en 1 pour J2
assert b.is_valid_move(0, 1) == False  # 0 occupé par J1
b.place_piece(3, 2)  # Place en 3 pour J2
assert b.is_valid_move(3, 0) == True  # 3 et 0 sont adjacents

print("✅ All Board tests passed!")
```

### Test 2: Winning Conditions

```python
from board import Board

b = Board()
print("Test 2.1: Horizontal win")
b.positions = [1, 1, 1, 2, 2, 2, 0, 0, 0]
assert b.check_winner(1) == True
assert b.check_winner(2) == True

print("Test 2.2: Vertical win")
b.positions = [1, 2, 0, 1, 2, 0, 1, 2, 0]
assert b.check_winner(1) == True

print("Test 2.3: Diagonal win")
b.positions = [1, 2, 0, 2, 1, 0, 0, 0, 1]
assert b.check_winner(1) == True

print("Test 2.4: No win yet")
b.positions = [1, 2, 0, 1, 2, 0, 0, 0, 0]
assert b.check_winner(1) == False
assert b.check_winner(2) == False

print("✅ All winning condition tests passed!")
```

### Test 3: Game Logic

```python
from game_logic import GameLogic, GamePhase, GameMode

g = GameLogic(GameMode.LOCAL)

print("Test 3.1: Initial state")
assert g.phase == GamePhase.PLACEMENT
assert g.current_player == 1
assert g.game_over == False

print("Test 3.2: Placement phase")
g.place_piece(0)  # J1 place
assert g.current_player == 2
g.place_piece(1)  # J2 place
assert g.current_player == 1

# Place 6 pions
for _ in range(2):  # 2 tours par joueur
    g.place_piece(3)  # J1
    g.place_piece(4)  # J2

print("Test 3.3: Movement phase starts")
assert g.phase == GamePhase.MOVEMENT

print("Test 3.4: Select and move")
g.select_piece(0)  # Sélectionner J1 en position 0
valid = g.valid_moves
assert 1 in valid or 3 in valid  # Doit avoir mouvements valides

g.move_piece(valid[0])  # Bouger
assert g.current_player == 2

print("✅ All GameLogic tests passed!")
```

### Test 4: AI Moves

```python
from board import Board
from ai import AIPlayer

b = Board()
b.place_piece(0, 1)
b.place_piece(1, 1)
b.place_piece(2, 2)
b.place_piece(3, 2)

print("Test 4.1: Easy AI")
ai = AIPlayer('easy')
move = ai.get_best_move(b, 2)
assert move is not None
assert len(move) == 2
print(f"Easy AI chose: {move}")

print("Test 4.2: Medium AI")
ai = AIPlayer('medium')
move = ai.get_best_move(b, 2)
assert move is not None
print(f"Medium AI chose: {move}")

print("Test 4.3: Hard AI")
ai = AIPlayer('hard')
move = ai.get_best_move(b, 2)
assert move is not None
print(f"Hard AI chose: {move}")

print("✅ All AI tests passed!")
```

## Performance Profiling

```python
import time
from board import Board
from ai import AIPlayer

# Test 1: Board operations
print("Profiling Board operations...")
b = Board()
for i in range(9):
    b.place_piece(i, 1 if i % 2 == 0 else 2)

start = time.time()
for _ in range(10000):
    b.check_winner(1)
elapsed = time.time() - start
print(f"check_winner() x10000: {elapsed:.3f}s ({elapsed*1000/10000:.2f}ms per call)")

# Test 2: AI Minimax
print("Profiling AI Minimax...")
ai = AIPlayer('hard')
start = time.time()
move = ai.get_best_move(b, 2)
elapsed = time.time() - start
print(f"Minimax move: {elapsed:.3f}s")

# Test 3: Full game simulation
print("Profiling full game...")
from game_logic import GameLogic, GameMode
g = GameLogic(GameMode.VS_AI, ai_difficulty='medium')
start = time.time()
moves = 0
while not g.game_over and moves < 100:
    if g.phase.name == 'PLACEMENT':
        pos = [p for p in range(9) if g.board.is_position_empty(p)][0]
        g.place_piece(pos)
    else:
        pieces = [p for p in range(9) if g.board.positions[p] == g.current_player]
        if pieces:
            g.select_piece(pieces[0])
            if g.valid_moves:
                g.move_piece(g.valid_moves[0])
    moves += 1

elapsed = time.time() - start
print(f"Simulated {moves} moves in {elapsed:.3f}s ({elapsed*1000/moves:.1f}ms per move)")
```

## Debug Mode

Activez le mode debug pour voir les infos :

```python
# Dans main.py, ajouter au début de GameScreen._on_board_click()
DEBUG = True

def _on_board_click(self, pos):
    if DEBUG:
        print(f"Click at position {pos}")
        state = self.game_logic.get_game_state()
        print(f"Board: {state['board']}")
        print(f"Phase: {state['phase']}")
        print(f"Player: {state['current_player']}")
    
    # ... reste du code ...
```

Ou lancer avec verbose :

```bash
python main.py --verbose
```

## Checklist de Déploiement

Avant de compiler pour Android, vérifier :

- [ ] `python main.py` fonctionne sans erreur
- [ ] Tous les clics fonctionnent
- [ ] L'IA joue correctement
- [ ] La victoire est détectée
- [ ] Les 3 niveaux IA fonctionnent
- [ ] Le bouton "Rejouer" réinitialise bien
- [ ] Le bouton "Menu" retourne au menu
- [ ] Aucune erreur dans la console

Ensuite :

```bash
# Compiler
buildozer android debug

# Installer
adb install -r bin/morabaraba-1.0-debug.apk

# Tester sur appareil
# Vérifier que tout fonctionne

# Compiler release pour Play Store
buildozer android release
```

---

Besoin d'aide ? Consultez les issues GitHub ou la documentation Kivy.
