# UI layer - user-facing surfaces
from ..types import ParseResult
from ..config import ROW_PROMPT, COL_PROMPT, INVALID_INPUT, CELL_TAKEN
from ..utils import parse_coordinate


def display_board(board) -> None:
    """Display the current board state."""
    print("\n  0 1 2")
    for row in range(3):
        row_str = f"{row} "
        for col in range(3):
            cell = board.cells[row][col]
            value = cell.value if cell.value else '-'
            row_str += f"{value} "
        print(row_str)
    print()


def get_user_input(current_player: str) -> ParseResult:
    """Get and parse user input for a move."""
    try:
        row_input = input(f"{ROW_PROMPT}")
        col_input = input(f"{COL_PROMPT}")
        
        row = parse_coordinate(row_input)
        col = parse_coordinate(col_input)
        
        if row is None or col is None:
            return ParseResult(success=False, error=INVALID_INPUT)
        
        return ParseResult(success=True, row=row, col=col)
    except (EOFError, KeyboardInterrupt):
        return ParseResult(success=False, error="Input cancelled")


def display_game_over(state) -> None:
    """Display game over message."""
    print("\n" + "=" * 20)
    if state.winner:
        print(f"Player {state.winner} wins!")
    else:
        print("It's a draw!")
    print("=" * 20)


def display_invalid_move() -> None:
    """Display message for invalid move attempt."""
    print(f"\n{CELL_TAKEN}\n")
