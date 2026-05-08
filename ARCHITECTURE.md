# ARCHITECTURE.md

Written by team-lead before spawning teammates. This is the shared blueprint —
teammates read it to understand what they are building and how their module fits.
Update it when the structure changes; do not let it drift from the actual code.

## Module Structure

- src/types/__init__.py: Pure type definitions for Cell, Board, Player, Move, GameState, ParseResult
- src/config/__init__.py: Game constants (BOARD_SIZE, EMPTY_SYMBOL, PLAYER_X/O, UI prompts)
- src/utils/__init__.py: Pure helper functions for coordinate parsing
- src/service/__init__.py: Business logic - apply_move, check_winner, is_board_full, game state management
- src/runtime/__init__.py: TicTacToeGame class - game flow orchestration
- src/runtime/entrypoint.py: Main entry point - CLI interaction loop
- src/ui/__init__.py: UI functions - display_board, get_user_input, display_game_over

## Interfaces

### types/__init__.py
- `Cell(value: Optional[Literal['X', 'O']] = None)` - single board cell
- `Board(cells: tuple[tuple[Cell, ...], ...])` - 3x3 grid
- `Player(symbol: Literal['X', 'O'])` - player representation
- `Move(player: Player, row: int, col: int)` - player move with validation
- `GameState(board: Board, current_player: Player, game_over: bool, winner: Optional[str])`
- `ParseResult(success: bool, row: Optional[int], col: Optional[int], error: Optional[str])`

### config/__init__.py
- BOARD_SIZE = 3
- PLAYER_X = Player(symbol='X')
- PLAYER_O = Player(symbol='O')
- ROW_PROMPT, COL_PROMPT, INVALID_INPUT, CELL_TAKEN

### utils/__init__.py
- `parse_coordinate(value: str) -> int | None`
- `is_valid_coordinate(value: str) -> bool`

### service/__init__.py
- `apply_move(board: Board, move: Move) -> Board`
- `check_winner(board: Board) -> str | None`
- `is_board_full(board: Board) -> bool`
- `get_next_player(current: Player) -> Player`
- `create_initial_state() -> GameState`
- `update_game_state(board: Board, current_player: Player) -> GameState`

### runtime/__init__.py
- `TicTacToeGame` class:
  - `get_current_player() -> Player`
  - `is_game_over() -> bool`
  - `get_winner() -> str | None`
  - `make_move(row: int, col: int) -> bool`
  - `get_board() -> Board`

### ui/__init__.py
- `display_board(board) -> None`
- `get_user_input(current_player: str) -> ParseResult`
- `display_game_over(state) -> None`
- `display_invalid_move() -> None`

### runtime/entrypoint.py
- `main()` - game loop that orchestrates UI and game logic

## Shared Data Structures

All types are defined in `types/__init__.py` and used throughout the stack:
- Move includes validation (row/col must be 0-2)
- GameState tracks board, current player, game_over, and winner
- ParseResult standardizes input parsing results

## External Dependencies

No external dependencies required. Uses only Python standard library.
