"""
Kivy UI components for Morabaraba game.
"""

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.widget import Widget
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.popup import Popup
from kivy.graphics import Color, Ellipse, Line, Rectangle
from kivy.clock import Clock
from kivy.core.window import Window
from game_logic import GameLogic, GameMode, GamePhase


Window.size = (600, 750)


class BoardWidget(Widget):
    """Custom widget to render the game board."""
    
    PIECE_RADIUS = 20
    LINE_WIDTH = 2
    HIGHLIGHT_RADIUS = 25
    
    def __init__(self, game_logic, on_click_callback=None, **kwargs):
        super().__init__(**kwargs)
        self.game_logic = game_logic
        self.on_click_callback = on_click_callback
        self.bind(size=self._on_size_change)
        self._calculate_positions()
    
    def _calculate_positions(self):
        """Calculate position coordinates based on widget size."""
        # Get board dimensions (square board with padding)
        padding = 30
        board_size = min(self.width, self.height) - 2 * padding
        start_x = self.x + (self.width - board_size) / 2
        start_y = self.y + (self.height - board_size) / 2
        
        # Grid positions (3x3)
        step = board_size / 2
        
        self.POSITIONS = [
            (start_x + 0 * step, start_y + 2 * step),      # 0 - top-left
            (start_x + 1 * step, start_y + 2 * step),      # 1 - top-center
            (start_x + 2 * step, start_y + 2 * step),      # 2 - top-right
            (start_x + 0 * step, start_y + 1 * step),      # 3 - middle-left
            (start_x + 1 * step, start_y + 1 * step),      # 4 - center
            (start_x + 2 * step, start_y + 1 * step),      # 5 - middle-right
            (start_x + 0 * step, start_y + 0 * step),      # 6 - bottom-left
            (start_x + 1 * step, start_y + 0 * step),      # 7 - bottom-center
            (start_x + 2 * step, start_y + 0 * step),      # 8 - bottom-right
        ]
        
        # Adjust piece size based on board size
        self.PIECE_RADIUS = max(12, board_size // 20)
        self.HIGHLIGHT_RADIUS = self.PIECE_RADIUS + 5
    
    def _on_size_change(self, instance, value):
        """Handle size changes."""
        self._calculate_positions()
        self.draw_board()
    
    def draw_board(self):
        """Draw the board with lines and pieces."""
        with self.canvas:
            self.canvas.clear()
            
            # White background
            Color(0.95, 0.95, 0.95, 1)
            Rectangle(pos=self.pos, size=self.size)
            
            # Draw lines first (so they're behind pieces)
            Color(0.3, 0.3, 0.3, 1)  # Dark gray
            self._draw_lines()
            
            # Draw pieces
            state = self.game_logic.get_game_state()
            self._draw_pieces(state)
            
            # Draw valid moves if a piece is selected
            if state['selected_piece'] is not None:
                Color(0.2, 0.8, 0.2, 0.4)  # Light green
                for pos in state['valid_moves']:
                    x, y = self.POSITIONS[pos]
                    Ellipse(pos=(x - self.HIGHLIGHT_RADIUS, y - self.HIGHLIGHT_RADIUS),
                           size=(self.HIGHLIGHT_RADIUS * 2, self.HIGHLIGHT_RADIUS * 2))
    
    def _draw_lines(self):
        """Draw the connection lines on the board."""
        from board import Board
        
        # Draw outer square
        corners = [0, 2, 8, 6, 0]  # Top-left, top-right, bottom-right, bottom-left, back to start
        for i in range(len(corners) - 1):
            x1, y1 = self.POSITIONS[corners[i]]
            x2, y2 = self.POSITIONS[corners[i + 1]]
            Line(points=[x1, y1, x2, y2], width=self.LINE_WIDTH)
        
        # Draw middle square
        middle_corners = [1, 5, 7, 3, 1]
        for i in range(len(middle_corners) - 1):
            x1, y1 = self.POSITIONS[middle_corners[i]]
            x2, y2 = self.POSITIONS[middle_corners[i + 1]]
            Line(points=[x1, y1, x2, y2], width=self.LINE_WIDTH)
        
        # Draw diagonals from center to corners
        for corner in [0, 2, 6, 8]:
            x1, y1 = self.POSITIONS[4]
            x2, y2 = self.POSITIONS[corner]
            Line(points=[x1, y1, x2, y2], width=self.LINE_WIDTH)
        
        # Draw cross (center to edges)
        for edge in [1, 3, 5, 7]:
            x1, y1 = self.POSITIONS[4]
            x2, y2 = self.POSITIONS[edge]
            Line(points=[x1, y1, x2, y2], width=self.LINE_WIDTH)
    
    def _draw_pieces(self, state):
        """Draw all pieces on the board."""
        board = state['board']
        selected = state['selected_piece']
        
        for pos in range(9):
            player = board[pos]
            x, y = self.POSITIONS[pos]
            
            if player == 1:
                Color(1, 0.2, 0.2, 1)  # Red for player 1
            elif player == 2:
                Color(0.2, 0.2, 1, 1)  # Blue for player 2
            else:
                Color(0.8, 0.8, 0.8, 1)  # Light gray for empty
            
            # Draw circle
            Ellipse(pos=(x - self.PIECE_RADIUS, y - self.PIECE_RADIUS),
                   size=(self.PIECE_RADIUS * 2, self.PIECE_RADIUS * 2))
            
            # Draw selection highlight
            if selected == pos:
                Color(1, 1, 0, 0.5)  # Yellow highlight
                Line(circle=(x, y, self.HIGHLIGHT_RADIUS), width=3)
    
    def on_touch_down(self, touch):
        """Handle touch/click on board."""
        if not self.collide_point(*touch.pos):
            return False
        
        # Find closest position
        for pos, (px, py) in enumerate(self.POSITIONS):
            dist = ((touch.x - px) ** 2 + (touch.y - py) ** 2) ** 0.5
            
            if dist <= self.PIECE_RADIUS + 10:  # Small tolerance
                if self.on_click_callback:
                    self.on_click_callback(pos)
                return True
        
        return False
    
    def update(self):
        """Update board display."""
        self.draw_board()


class GameScreen(BoxLayout):
    """Main game screen."""
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = 'vertical'
        self.padding = 10
        self.spacing = 10
        
        # Initialize game
        self.game_logic = None
        self.board_widget = None
        self.status_label = None
        self.ai_task = None
        
        self._show_mode_select()
    
    def _show_mode_select(self):
        """Show mode selection screen."""
        self.clear_widgets()
        
        layout = BoxLayout(orientation='vertical', padding=20, spacing=20)
        
        layout.add_widget(Label(text='Morabaraba', size_hint_y=0.2,
                               font_size='32sp'))
        layout.add_widget(Label(text='Choisir le mode de jeu',
                               size_hint_y=0.2))
        
        btn_local = Button(text='Joueur vs Joueur', size_hint_y=0.3)
        btn_local.bind(on_press=self._start_local_game)
        layout.add_widget(btn_local)
        
        btn_ai = Button(text='Joueur vs IA', size_hint_y=0.3)
        btn_ai.bind(on_press=self._show_difficulty_select)
        layout.add_widget(btn_ai)
        
        self.add_widget(layout)
    
    def _show_difficulty_select(self, *args):
        """Show difficulty selection."""
        self.clear_widgets()
        
        layout = BoxLayout(orientation='vertical', padding=20, spacing=20)
        
        layout.add_widget(Label(text='Choisir la difficulté IA',
                               size_hint_y=0.2, font_size='24sp'))
        
        btn_easy = Button(text='Facile', size_hint_y=0.3)
        btn_easy.bind(on_press=lambda x: self._start_ai_game('easy'))
        layout.add_widget(btn_easy)
        
        btn_medium = Button(text='Moyen', size_hint_y=0.3)
        btn_medium.bind(on_press=lambda x: self._start_ai_game('medium'))
        layout.add_widget(btn_medium)
        
        btn_hard = Button(text='Difficile', size_hint_y=0.3)
        btn_hard.bind(on_press=lambda x: self._start_ai_game('hard'))
        layout.add_widget(btn_hard)
        
        btn_back = Button(text='Retour', size_hint_y=0.1)
        btn_back.bind(on_press=self._show_mode_select)
        layout.add_widget(btn_back)
        
        self.add_widget(layout)
    
    def _start_local_game(self, *args):
        """Start local multiplayer game."""
        self.game_logic = GameLogic(GameMode.LOCAL)
        self._setup_game_screen()
    
    def _start_ai_game(self, difficulty, *args):
        """Start game against AI."""
        self.game_logic = GameLogic(GameMode.VS_AI, ai_difficulty=difficulty)
        self._setup_game_screen()
    
    def _setup_game_screen(self):
        """Setup the main game screen."""
        self.clear_widgets()
        
        # Top info panel
        info_layout = BoxLayout(size_hint_y=0.15, spacing=10, padding=10)
        
        self.status_label = Label(text='', size_hint_x=0.7)
        info_layout.add_widget(self.status_label)
        
        btn_reset = Button(text='Rejouer', size_hint_x=0.15)
        btn_reset.bind(on_press=self._reset_game)
        info_layout.add_widget(btn_reset)
        
        btn_menu = Button(text='Menu', size_hint_x=0.15)
        btn_menu.bind(on_press=self._back_to_menu)
        info_layout.add_widget(btn_menu)
        
        self.add_widget(info_layout)
        
        # Board
        self.board_widget = BoardWidget(
            self.game_logic,
            on_click_callback=self._on_board_click,
            size_hint_y=0.85
        )
        self.add_widget(self.board_widget)
        
        self._update_status()
        
        # Schedule AI moves
        self._schedule_ai_move()
    
    def _on_board_click(self, pos):
        """Handle board click."""
        if self.game_logic.game_over:
            return
        
        if self.game_logic.is_ai_turn:
            return
        
        state = self.game_logic.get_game_state()
        
        if state['phase'] == GamePhase.PLACEMENT:
            self.game_logic.place_piece(pos)
        else:  # MOVEMENT
            if state['selected_piece'] is None:
                self.game_logic.select_piece(pos)
            elif pos == state['selected_piece']:
                self.game_logic.select_piece(pos)
            elif pos in state['valid_moves']:
                self.game_logic.move_piece(pos)
                self._schedule_ai_move()
        
        self._update_status()
        self.board_widget.update()
    
    def _schedule_ai_move(self):
        """Schedule AI move with delay."""
        if self.game_logic.is_ai_turn and not self.game_logic.game_over:
            if self.ai_task:
                self.ai_task.cancel()
            self.ai_task = Clock.schedule_once(self._execute_ai_move, 1.0)
    
    def _execute_ai_move(self, *args):
        """Execute AI move."""
        state = self.game_logic.get_game_state()
        
        if state['phase'] == GamePhase.PLACEMENT:
            pos = self.game_logic.get_ai_move()
            if pos is not None:
                self.game_logic.place_piece(pos)
        else:  # MOVEMENT
            move = self.game_logic.get_ai_move()
            if move:
                from_pos, to_pos = move
                self.game_logic.select_piece(from_pos)
                self.game_logic.move_piece(to_pos)
        
        self._update_status()
        self.board_widget.update()
        
        self._schedule_ai_move()
    
    def _update_status(self):
        """Update status label."""
        state = self.game_logic.get_game_state()
        
        if state['game_over']:
            if state['winner'] == 0:
                msg = "Égalité! Personne n'a gagné."
            else:
                msg = f"Joueur {state['winner']} a gagné! 🎉"
            self.status_label.text = msg
        else:
            phase_name = "Placement" if state['phase'] == GamePhase.PLACEMENT else "Mouvement"
            player_color = "🔴" if state['current_player'] == 1 else "🔵"
            self.status_label.text = f"Phase: {phase_name} | {player_color} Joueur {state['current_player']}"
    
    def _reset_game(self, *args):
        """Reset to mode selection."""
        if self.ai_task:
            self.ai_task.cancel()
        self._show_mode_select()
    
    def _back_to_menu(self, *args):
        """Go back to main menu."""
        if self.ai_task:
            self.ai_task.cancel()
        self._show_mode_select()


class MorabarabaApp(App):
    """Main application class."""
    
    def build(self):
        self.title = 'Morabaraba'
        return GameScreen()


if __name__ == '__main__':
    MorabarabaApp().run()
