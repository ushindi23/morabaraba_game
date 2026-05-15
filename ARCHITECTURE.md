# Architecture Technique de Morabaraba

## Vue d'ensemble

```
┌─────────────────────────────────────────┐
│         Kivy Application                 │
│  (UI et interactions utilisateur)        │
└──────────────────┬──────────────────────┘
                   │
        ┌──────────┼──────────┐
        │          │          │
        ▼          ▼          ▼
   GameLogic   GameScreen  BoardWidget
   (Logique)   (Interface) (Rendu)
        │
        ├──────────────┬──────────────┐
        │              │              │
        ▼              ▼              ▼
      Board           AI           GamePhase
    (État)      (Stratégie)      (Gestion)
```

## Architecture Modulaire

### 1. **board.py** - Modèle du Plateau

Responsabilités :
- Représenter l'état du plateau (9 positions)
- Gérer la matrice d'adjacence des connexions
- Valider les coups
- Détecter les combinaisons gagnantes

```
Board
├── positions[9]     # État: 0=vide, 1=J1, 2=J2
├── ADJACENCY{}      # Graphe de connexions
├── WINNING_COMBOS[] # Toutes les alignements
└── Méthodes
    ├── is_position_empty(pos)
    ├── is_valid_move(from, to)
    ├── place_piece(pos, player)
    ├── move_piece(from, to, player)
    ├── check_winner(player)
    └── get_valid_moves(from_pos, player)
```

**Graphe d'adjacence :**
```
0 - 1 - 2
|   |   |
3 - 4 - 5
|   |   |
6 - 7 - 8

Position 4 (centre) : connectée à TOUS
Position 0,2,6,8 (coins) : connectées à 3 autres
Position 1,3,5,7 (arêtes) : connectées à 3 autres
```

### 2. **game_logic.py** - Orchestration du Jeu

Responsabilités :
- Gérer les phases (Placement/Mouvement)
- Gérer les tours et l'alternance des joueurs
- Interface avec l'IA
- Encapsuler l'état du jeu

```
GameLogic
├── board: Board
├── phase: GamePhase (PLACEMENT | MOVEMENT)
├── current_player: int (1 ou 2)
├── selected_piece: int ou None
├── game_over: bool
├── winner: int
└── Méthodes
    ├── place_piece(pos)
    ├── select_piece(pos)
    ├── move_piece(to_pos)
    ├── get_game_state()
    └── get_ai_move()
```

**État du jeu :**
- **Placement** : Chaque joueur place 3 pions tour par tour
- **Mouvement** : Les joueurs bougent leurs pions
- **Game Over** : Quand un joueur gagne ou égalité atteinte

### 3. **ai.py** - Logique de l'IA

Responsabilités :
- Choisir les meilleurs coups selon la difficulté
- Implémenter 3 stratégies différentes

```
AIPlayer
├── difficulty: str ('easy', 'medium', 'hard')
└── Stratégies
    ├── easy
    │  ├── Gagner si possible immédiatement
    │  ├── Bloquer victoire adverse
    │  └── Sinon, coup aléatoire
    │
    ├── medium
    │  ├── Gagner si possible
    │  ├── Bloquer victoire adverse
    │  ├── Créer des menaces (2 pions alignés)
    │  └── Sinon, coup aléatoire
    │
    └── hard
       ├── Gagner si possible
       ├── Bloquer victoire adverse
       └── Minimax (profondeur 4) pour analyse stratégique
```

**Algorithme Minimax :**
```
Minimiser le score adverse | Maximiser mon score
         ↓
    Profondeur 4
    ├── Générer tous les coups possibles
    ├── Pour chaque coup:
    │   ├── Simuler le mouvement
    │   ├── Évaluer récursivement
    │   └── Noter le meilleur
    └── Retourner le coup avec le score optimal
```

### 4. **main.py** - Interface Kivy

Responsabilités :
- Rendu graphique du plateau
- Gestion des interactions utilisateur
- Orchestration de l'UI
- Gestion de l'IA asynchrone

```
MorabarabaApp
└── GameScreen (BoxLayout)
    ├── BoardWidget (Custom Widget)
    │  ├── positions[9]
    │  ├── Rendu: lignes, cercles, surlignage
    │  └── on_touch_down() → callbacks
    └── UI Components
       ├── Status Label (joueur actuel, phase)
       ├── Button "Rejouer"
       └── Button "Menu"
```

**Cycle de rendu :**
```
on_touch_down()
    ↓
_on_board_click(pos)
    ↓
game_logic.place_piece() ou move_piece()
    ↓
board_widget.update()
    ↓
BoardWidget.draw_board()
    ├── Clear canvas
    ├── Draw lines
    ├── Draw pieces
    └── Draw highlights
```

## Flux de Jeu

### Phase Placement

```
┌─────────────────────────────────┐
│ Joueur 1 clique (position vide) │
└──────────────┬──────────────────┘
               │
               ▼
     ┌──────────────────────┐
     │ place_piece(pos, 1)  │
     │ pieces_placed[1] += 1│
     └──────────┬───────────┘
                │
                ▼
     ┌──────────────────────────────┐
     │ Tous 6 pions placés ?        │
     │ (3 par joueur)               │
     └──────────┬───────┬───────────┘
                │ Non   │ Oui
                │       ▼
                │   phase = MOVEMENT
                │       ↓
                ▼   Montrer positions valides
        _next_turn()
                │
                ▼
        Joueur 2 clique...
```

### Phase Mouvement

```
┌──────────────────────────────────┐
│ Joueur clique sur son pion       │
└──────────────┬───────────────────┘
               │
               ▼
      select_piece(pos)
      ├── Valider propriété
      └── Récupérer coups valides
               │
               ▼
      Surligner le pion en jaune
      Afficher positions valides en vert
               │
               ▼
      Joueur clique position verte
               │
               ▼
      move_piece(to_pos)
      ├── Valider le coup
      ├── Déplacer le pion
      ├── Vérifier victoire
      └── Alterner joueur
               │
               ▼
      Afficher le nouveau état
```

## Gestion de l'IA Asynchrone

L'IA s'exécute sans bloquer l'UI grâce à `Clock.schedule_once()` de Kivy :

```python
def _schedule_ai_move(self):
    if self.game_logic.is_ai_turn:
        self.ai_task = Clock.schedule_once(
            self._execute_ai_move,
            1.0  # Délai de 1 seconde
        )

def _execute_ai_move(self, dt):
    move = self.game_logic.get_ai_move()
    # Exécuter le coup
    self._update_status()
    self.board_widget.update()
    self._schedule_ai_move()  # Boucle
```

**Avantages :**
- UI reste réactive
- Les animations s'affichent correctement
- Pas de freezing sur l'écran

## Optimisations Performances

### 1. **Caching et Copie de Plateau**

```python
# Au lieu de modifier le plateau réel
test_board = board.copy()  # Copie peu coûteuse
test_board.move_piece(...)
if test_board.check_winner():
    # Utiliser ce coup
```

### 2. **Profondeur Minimax Limitée**

```python
# Difficulty: easy/medium/hard
score = self._minimax(board, player, depth=4, ...)
# Profondeur 4 = 4-5 niveaux de coups à prévoir
# Assez pour être intelligent, assez rapide
```

### 3. **Détection Précoce de Victoire**

```python
# Dans le minimax
if board.check_winner(ai_player):
    return 100 - depth  # Score immédiatement
# Pas besoin d'explorer plus loin
```

### 4. **Graphe d'Adjacence Précompilé**

```python
# Dans Board
ADJACENCY = {
    0: [1, 3, 4],
    ...
}
# Pas de calcul à chaque coup
```

## Conception de l'Interface

### Principes

1. **Minimalisme** : Pas de distraction, juste le plateau et les infos nécessaires
2. **Feedback visuel** : Surlignage des pions et positions valides
3. **Responsive** : S'adapte aux touches et souris
4. **Accessibilité** : Texte lisible, couleurs contrastées

### Zones de l'écran

```
┌────────────────────────────────┐
│  Status | Rejouer | Menu       │  15% hauteur
├────────────────────────────────┤
│                                │
│         Plateau Kivy           │  85% hauteur
│         9 positions            │
│         Lignes de connexion    │
│         Pions (rouge/bleu)     │
│         Surlignages            │
│                                │
└────────────────────────────────┘
```

## Extension et Customization

### Ajouter une Nouvelle Difficulté IA

1. Modifier `ai.py` :

```python
def get_best_move(self, board, ai_player):
    if self.difficulty == 'expert':
        return self._expert_move(board, ai_player)
```

2. Modifier `main.py` : Ajouter bouton "Expert"

### Ajouter des Thèmes de Couleur

```python
# Dans BoardWidget
THEMES = {
    'default': {
        'p1': (1, 0.2, 0.2),  # Rouge
        'p2': (0.2, 0.2, 1),  # Bleu
    },
    'dark': {
        'p1': (1, 0.5, 0.2),  # Orange
        'p2': (0.2, 1, 1),    # Cyan
    }
}
```

### Ajouter des Effets Sonores

```python
from kivy.core.audio import SoundLoader

sound = SoundLoader.load('assets/move.wav')
sound.play()
```

## Complexité Algorithmique

| Opération | Complexité | Notes |
|-----------|-----------|-------|
| check_winner() | O(1) | 8 combos fixes |
| get_valid_moves() | O(1) | Adjacence précompilée |
| is_valid_move() | O(1) | Lookup rapide |
| place_piece() | O(1) | Assignment simple |
| move_piece() | O(1) | 2 assignments |
| minimax(depth=4) | O(b^4) | b=≈6 coups moyens |
| Partie complète | O(n) | n=≈30-50 coups |

**Minimax avec depth=4 :**
- Nœuds explorés : 6^4 ≈ 1296
- Temps : <100ms sur appareil moderne

## Diagramme d'État du Jeu

```
┌─────────┐
│  START  │
└────┬────┘
     │
     ▼
┌──────────────────┐
│   PLACEMENT      │
│  Chaque joueur   │
│  place 3 pions   │
└────┬─────────────┘
     │ Tous 6 pions placés
     ▼
┌──────────────────┐
│   MOVEMENT       │
│  Joueurs bougent │
│  les pions       │
└────┬──────────────┘
     │
     ├─ Gagnant détecté
     │       ▼
     │  ┌────────────┐
     │  │ GAME OVER  │
     │  │ Gagnant: J1│
     │  │        ou  │
     │  │        J2  │
     │  │        ou  │
     │  │      DRAW  │
     │  └───┬────────┘
     │      │
     └──────┴──► Rejouer ?
                │
                ▼
              RESET

```

---

**Note de Performance :** Le jeu est optimisé pour fonctionner sur des appareils Android bas de gamme (API 21+) avec < 50MB RAM.

