# Runtime layer - app lifecycle and orchestration
from ..types import Move, GameState, Player
from ..config import PLAYER_X, PLAYER_O
from ..service import apply_move, update_game_state, get_next_player


class TicTacToeGame:
    """Main game controller that orchestrates the game flow."""
    
    def __init__(self):
        self.state = self._create_initial_state()
    
    def _create_initial_state(self) -> GameState:
        """Create initial game state."""
        from ..service import create_initial_state
        return create_initial_state()
    
    def get_current_player(self) -> Player:
        """Get the current player."""
        return self.state.current_player
    
    def is_game_over(self) -> bool:
        """Check if the game has ended."""
        return self.state.game_over
    
    def get_winner(self) -> str | None:
        """Get the winner if there is one."""
        return self.state.winner
    
    def make_move(self, row: int, col: int) -> bool:
        """Attempt to make a move. Returns True if successful."""
        if self.state.game_over:
            return False
        
        from ..types import Move as MoveType
        move = MoveType(player=self.state.current_player, row=row, col=col)
        
        new_board = apply_move(self.state.board, move)
        new_player = get_next_player(self.state.current_player)
        self.state = update_game_state(new_board, new_player)
        
        return True
    
    def get_board(self):
        """Get the current board state."""
        return self.state.board
