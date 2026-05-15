"""
Board representation and adjacency logic for Morabaraba game.
"""


class Board:
    """Represents the 9-position game board with connection graph."""
    
    # Positions:
    #   0 - 1 - 2
    #   |   |   |
    #   3 - 4 - 5
    #   |   |   |
    #   6 - 7 - 8
    
    # Adjacency matrix: which positions are connected
    ADJACENCY = {
        0: [1, 3, 4],
        1: [0, 2, 4],
        2: [1, 4, 5],
        3: [0, 4, 6],
        4: [0, 1, 2, 3, 5, 6, 7, 8],  # Center is connected to all
        5: [2, 4, 8],
        6: [3, 4, 7],
        7: [6, 4, 8],
        8: [5, 4, 7]
    }
    
    # Winning combinations (all possible alignments of 3)
    WINNING_COMBOS = [
        [0, 1, 2],  # top horizontal
        [3, 4, 5],  # middle horizontal
        [6, 7, 8],  # bottom horizontal
        [0, 3, 6],  # left vertical
        [1, 4, 7],  # center vertical
        [2, 5, 8],  # right vertical
        [0, 4, 8],  # diagonal top-left to bottom-right
        [2, 4, 6],  # diagonal top-right to bottom-left
    ]
    
    def __init__(self):
        """Initialize the board. 0 = empty, 1 = player1, 2 = player2."""
        self.positions = [0] * 9
    
    def is_position_empty(self, pos):
        """Check if a position is empty."""
        if pos < 0 or pos > 8:
            return False
        return self.positions[pos] == 0
    
    def is_valid_move(self, from_pos, to_pos):
        """Check if a move from from_pos to to_pos is valid."""
        # Check bounds
        if from_pos < 0 or from_pos > 8 or to_pos < 0 or to_pos > 8:
            return False
        
        # Target must be empty
        if not self.is_position_empty(to_pos):
            return False
        
        # Positions must be adjacent
        if to_pos not in self.ADJACENCY[from_pos]:
            return False
        
        return True
    
    def place_piece(self, pos, player):
        """Place a piece on the board for a player (1 or 2)."""
        # Validate position and player
        if pos < 0 or pos > 8 or player < 1 or player > 2:
            return False
        
        if self.is_position_empty(pos):
            self.positions[pos] = player
            return True
        return False
    
    def move_piece(self, from_pos, to_pos, player):
        """Move a piece from one position to another."""
        # Validate positions and player
        if from_pos < 0 or from_pos > 8 or to_pos < 0 or to_pos > 8 or player < 1 or player > 2:
            return False
        
        if self.positions[from_pos] == player and self.is_valid_move(from_pos, to_pos):
            self.positions[from_pos] = 0
            self.positions[to_pos] = player
            return True
        return False
    
    def get_valid_moves(self, from_pos, player):
        """Get list of valid destination positions for a piece."""
        # Check bounds
        if from_pos < 0 or from_pos > 8:
            return []
        
        if self.positions[from_pos] != player:
            return []
        
        valid_moves = []
        for to_pos in self.ADJACENCY[from_pos]:
            if self.is_position_empty(to_pos):
                valid_moves.append(to_pos)
        
        return valid_moves
    
    def check_winner(self, player):
        """Check if a player has won (3 in a row)."""
        for combo in self.WINNING_COMBOS:
            if all(self.positions[pos] == player for pos in combo):
                return True
        return False
    
    def get_player_pieces(self, player):
        """Get all positions where player has pieces."""
        return [pos for pos in range(9) if self.positions[pos] == player]
    
    def count_pieces(self, player):
        """Count how many pieces a player has on the board."""
        return sum(1 for pos in self.positions if pos == player)
    
    def get_empty_positions(self):
        """Get all empty positions."""
        return [pos for pos in range(9) if self.positions[pos] == 0]
    
    def reset(self):
        """Reset the board to initial state."""
        self.positions = [0] * 9
    
    def copy(self):
        """Create a deep copy of the board."""
        new_board = Board()
        new_board.positions = self.positions.copy()
        return new_board
