"""
AI player logic with different difficulty levels.
"""

import random
from board import Board


class AIPlayer:
    """Implements AI opponent with adjustable difficulty."""
    
    def __init__(self, difficulty='medium'):
        """Initialize AI with difficulty level.
        
        Args:
            difficulty: 'easy', 'medium', or 'hard'
        """
        self.difficulty = difficulty
    
    def get_best_move(self, board, ai_player):
        """Get best move for AI.
        
        Args:
            board: Current board state
            ai_player: AI player number (1 or 2)
            
        Returns:
            tuple: (from_pos, to_pos) or None
        """
        opponent = 3 - ai_player  # If AI is 2, opponent is 1; if 1, opponent is 2
        
        # Try to win immediately
        move = self._find_winning_move(board, ai_player)
        if move:
            return move
        
        # Block opponent's winning move
        move = self._find_winning_move(board, opponent)
        if move:
            return move
        
        if self.difficulty == 'easy':
            return self._get_random_move(board, ai_player)
        
        elif self.difficulty == 'medium':
            # Try to create threats
            move = self._find_threat_move(board, ai_player)
            if move:
                return move
            return self._get_random_move(board, ai_player)
        
        else:  # hard
            # Use minimax for best strategic play
            move = self._minimax_move(board, ai_player, depth=4)
            if move:
                return move
            return self._get_random_move(board, ai_player)
    
    def _find_winning_move(self, board, player):
        """Find a move that wins immediately."""
        pieces = board.get_player_pieces(player)
        
        for from_pos in pieces:
            valid_moves = board.get_valid_moves(from_pos, player)
            for to_pos in valid_moves:
                # Simulate the move
                test_board = board.copy()
                test_board.move_piece(from_pos, to_pos, player)
                
                # Check if it's a win
                if test_board.check_winner(player):
                    return (from_pos, to_pos)
        
        return None
    
    def _find_threat_move(self, board, player):
        """Find a move that creates a winning threat (2 in a row)."""
        best_moves = []
        pieces = board.get_player_pieces(player)
        
        for from_pos in pieces:
            valid_moves = board.get_valid_moves(from_pos, player)
            for to_pos in valid_moves:
                test_board = board.copy()
                test_board.move_piece(from_pos, to_pos, player)
                
                # Count how many winning combos have 2 of our pieces
                threat_count = self._count_threats(test_board, player)
                
                if threat_count > 0:
                    best_moves.append((from_pos, to_pos, threat_count))
        
        if best_moves:
            # Return move with highest threat count
            best_moves.sort(key=lambda x: x[2], reverse=True)
            return (best_moves[0][0], best_moves[0][1])
        
        return None
    
    def _count_threats(self, board, player):
        """Count how many winning combos have exactly 2 pieces of player."""
        threat_count = 0
        
        for combo in Board.WINNING_COMBOS:
            piece_count = sum(1 for pos in combo if board.positions[pos] == player)
            if piece_count == 2:
                # Check if third position is empty
                empty_count = sum(1 for pos in combo if board.positions[pos] == 0)
                if empty_count > 0:
                    threat_count += 1
        
        return threat_count
    
    def _minimax_move(self, board, ai_player, depth=4):
        """Use minimax algorithm to find best move."""
        opponent = 3 - ai_player
        best_score = float('-inf')
        best_move = None
        
        pieces = board.get_player_pieces(ai_player)
        
        for from_pos in pieces:
            valid_moves = board.get_valid_moves(from_pos, ai_player)
            for to_pos in valid_moves:
                test_board = board.copy()
                test_board.move_piece(from_pos, to_pos, ai_player)
                
                # Check win condition
                if test_board.check_winner(ai_player):
                    return (from_pos, to_pos)
                
                score = self._minimax(test_board, opponent, depth - 1, ai_player, False)
                
                if score > best_score:
                    best_score = score
                    best_move = (from_pos, to_pos)
        
        return best_move
    
    def _minimax(self, board, player, depth, ai_player, is_maximizing):
        """Minimax recursive function."""
        opponent = 3 - player
        
        # Terminal conditions
        if board.check_winner(ai_player):
            return 100 - depth
        if board.check_winner(opponent):
            return -100 + depth
        
        if depth == 0:
            # Evaluate position
            return self._evaluate_position(board, ai_player)
        
        if is_maximizing:
            max_score = float('-inf')
            pieces = board.get_player_pieces(ai_player)
            
            for from_pos in pieces:
                valid_moves = board.get_valid_moves(from_pos, ai_player)
                for to_pos in valid_moves:
                    test_board = board.copy()
                    test_board.move_piece(from_pos, to_pos, ai_player)
                    
                    score = self._minimax(test_board, opponent, depth - 1, ai_player, False)
                    max_score = max(score, max_score)
            
            return max_score if max_score != float('-inf') else 0
        else:
            min_score = float('inf')
            pieces = board.get_player_pieces(opponent)
            
            for from_pos in pieces:
                valid_moves = board.get_valid_moves(from_pos, opponent)
                for to_pos in valid_moves:
                    test_board = board.copy()
                    test_board.move_piece(from_pos, to_pos, opponent)
                    
                    score = self._minimax(test_board, ai_player, depth - 1, ai_player, True)
                    min_score = min(score, min_score)
            
            return min_score if min_score != float('inf') else 0
    
    def _evaluate_position(self, board, ai_player):
        """Evaluate board position without win/loss."""
        opponent = 3 - ai_player
        score = 0
        
        # Favor number of threats
        score += self._count_threats(board, ai_player) * 10
        score -= self._count_threats(board, opponent) * 8
        
        # Favor pieces in center
        center_piece = board.positions[4]
        if center_piece == ai_player:
            score += 5
        elif center_piece == opponent:
            score -= 5
        
        return score
    
    def _get_random_move(self, board, player):
        """Get a random valid move."""
        pieces = board.get_player_pieces(player)
        
        if not pieces:
            return None
        
        # Create a copy to avoid modifying while iterating
        remaining_pieces = pieces.copy()
        
        while remaining_pieces:
            from_pos = random.choice(remaining_pieces)
            valid_moves = board.get_valid_moves(from_pos, player)
            
            if valid_moves:
                to_pos = random.choice(valid_moves)
                return (from_pos, to_pos)
            
            remaining_pieces.remove(from_pos)
        
        return None
