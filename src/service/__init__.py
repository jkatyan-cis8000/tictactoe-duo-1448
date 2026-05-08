# Service layer - business logic for Tic-Tac-Toe
from ..types import Board, Player, Move, GameState, Cell
from ..config import PLAYER_X, PLAYER_O


def apply_move(board: Board, move: Move) -> Board:
    """Apply a move to the board and return the new board state."""
    if board.cells[move.row][move.col].value is not None:
        raise ValueError("Cell is already occupied")
    
    new_row = tuple(
        Cell(value=move.player.symbol) if i == move.col else cell
        for i, cell in enumerate(board.cells[move.row])
    )
    new_cells = tuple(
        new_row if i == move.row else board.cells[i]
        for i in range(3)
    )
    return Board(cells=new_cells)


def check_winner(board: Board) -> str | None:
    """Check if there is a winner. Returns 'X', 'O', or None."""
    # Check rows
    for row in range(3):
        if (board.cells[row][0].value and
            board.cells[row][0].value == board.cells[row][1].value ==
            board.cells[row][2].value):
            return board.cells[row][0].value
    
    # Check columns
    for col in range(3):
        if (board.cells[0][col].value and
            board.cells[0][col].value == board.cells[1][col].value ==
            board.cells[2][col].value):
            return board.cells[0][col].value
    
    # Check diagonals
    if (board.cells[0][0].value and
        board.cells[0][0].value == board.cells[1][1].value ==
        board.cells[2][2].value):
        return board.cells[0][0].value
    
    if (board.cells[0][2].value and
        board.cells[0][2].value == board.cells[1][1].value ==
        board.cells[2][0].value):
        return board.cells[0][2].value
    
    return None


def is_board_full(board: Board) -> bool:
    """Check if the board is completely filled."""
    for row in range(3):
        for col in range(3):
            if board.cells[row][col].value is None:
                return False
    return True


def get_next_player(current: Player) -> Player:
    """Return the next player."""
    return PLAYER_O if current == PLAYER_X else PLAYER_X


def create_initial_state() -> GameState:
    """Create the initial game state."""
    return GameState(
        board=Board.empty(),
        current_player=PLAYER_X,
        game_over=False,
        winner=None
    )


def update_game_state(board: Board, current_player: Player) -> GameState:
    """Update game state based on current board and player."""
    winner = check_winner(board)
    full = is_board_full(board)
    
    return GameState(
        board=board,
        current_player=current_player,
        game_over=winner is not None or full,
        winner=winner
    )
