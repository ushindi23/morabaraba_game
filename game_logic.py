"""
Game logic and state management for Morabaraba game.
"""

from enum import Enum
from board import Board


class GamePhase(Enum):
    """Game phases."""
    PLACEMENT = 1
    MOVEMENT = 2


class GameMode(Enum):
    """Game modes."""
    LOCAL = 1
    VS_AI = 2


class GameLogic:
    """Manages game rules, turns, and state."""
    
    PIECES_PER_PLAYER = 3
    MAX_MOVES_NO_WINNER = 50  # Draw condition
    
    def __init__(self, mode=GameMode.LOCAL, ai_difficulty='medium'):
        """Initialize a new game.
        
        Args:
            mode: GameMode.LOCAL or GameMode.VS_AI
            ai_difficulty: 'easy', 'medium', or 'hard'
        """
        self.board = Board()
        self.mode = mode
        self.ai_difficulty = ai_difficulty
        self.phase = GamePhase.PLACEMENT
        self.current_player = 1  # Player 1 starts
        self.move_count = 0
        self.game_over = False
        self.winner = None
        self.selected_piece = None
        self.valid_moves = []
        
        # Track pieces placed by each player
        self.pieces_placed = {1: 0, 2: 0}
    
    @property
    def is_ai_turn(self):
        """Check if it's AI's turn (only if VS_AI mode and player 2)."""
        return self.mode == GameMode.VS_AI and self.current_player == 2
    
    def get_game_state(self):
        """Get complete game state for UI rendering."""
        return {
            'board': self.board.positions.copy(),
            'phase': self.phase,
            'current_player': self.current_player,
            'game_over': self.game_over,
            'winner': self.winner,
            'selected_piece': self.selected_piece,
            'valid_moves': self.valid_moves.copy(),
            'pieces_placed': self.pieces_placed.copy(),
            'move_count': self.move_count,
        }
    
    def select_piece(self, pos):
        """Select a piece for movement or get valid moves."""
        # Validate position
        if pos < 0 or pos > 8:
            return False
        
        if self.game_over or self.phase != GamePhase.MOVEMENT:
            return False
        
        # If same piece selected, deselect
        if self.selected_piece == pos:
            self.selected_piece = None
            self.valid_moves = []
            return True
        
        # Check if it's the current player's piece
        if self.board.positions[pos] == self.current_player:
            self.selected_piece = pos
            self.valid_moves = self.board.get_valid_moves(pos, self.current_player)
            return True
        
        return False
    
    def place_piece(self, pos):
        """Place a piece during placement phase."""
        # Validate position
        if pos < 0 or pos > 8:
            return False
        
        if self.game_over or self.phase != GamePhase.PLACEMENT:
            return False
        
        if not self.board.is_position_empty(pos):
            return False
        
        # Place the piece
        self.board.place_piece(pos, self.current_player)
        self.pieces_placed[self.current_player] += 1
        
        # Check if placement phase is complete
        if (self.pieces_placed[1] == self.PIECES_PER_PLAYER and
            self.pieces_placed[2] == self.PIECES_PER_PLAYER):
            self.phase = GamePhase.MOVEMENT
        
        self._next_turn()
        return True
    
    def move_piece(self, to_pos):
        """Move selected piece to target position."""
        # Validate position
        if to_pos < 0 or to_pos > 8:
            return False
        
        if self.game_over or self.phase != GamePhase.MOVEMENT:
            return False
        
        if self.selected_piece is None:
            return False
        
        if to_pos not in self.valid_moves:
            return False
        
        # Move the piece
        self.board.move_piece(self.selected_piece, to_pos, self.current_player)
        self.selected_piece = None
        self.valid_moves = []
        self.move_count += 1
        
        # Check win condition
        if self.board.check_winner(self.current_player):
            self.game_over = True
            self.winner = self.current_player
            return True
        
        # Check draw condition (too many moves with no winner)
        if self.move_count >= self.MAX_MOVES_NO_WINNER:
            self.game_over = True
            self.winner = 0  # Draw
            return True
        
        self._next_turn()
        return True
    
    def _next_turn(self):
        """Switch to next player's turn."""
        self.current_player = 2 if self.current_player == 1 else 1
    
    def get_ai_move(self):
        """Get AI move for current game state."""
        if self.phase == GamePhase.PLACEMENT:
            return self._get_ai_placement_move()
        else:
            return self._get_ai_movement_move()
    
    def _get_ai_placement_move(self):
        """AI decides where to place a piece."""
        # For placement, just take any empty position with some strategy
        empty_pos = self.board.get_empty_positions()
        
        if not empty_pos:
            return None
        
        if self.ai_difficulty == 'easy':
            import random
            return random.choice(empty_pos)
        else:
            # Prefer center positions in difficult modes
            preferred = [4, 1, 3, 5, 7]  # Center, then edges
            for pos in preferred:
                if pos in empty_pos:
                    return pos
            return empty_pos[0]
    
    def _get_ai_movement_move(self):
        """AI decides which piece to move and where."""
        from ai import AIPlayer
        ai = AIPlayer(self.ai_difficulty)
        return ai.get_best_move(self.board, 2)  # Player 2 is AI
    
    def reset(self):
        """Reset game to initial state."""
        self.board.reset()
        self.phase = GamePhase.PLACEMENT
        self.current_player = 1
        self.move_count = 0
        self.game_over = False
        self.winner = None
        self.selected_piece = None
        self.valid_moves = []
        self.pieces_placed = {1: 0, 2: 0}
