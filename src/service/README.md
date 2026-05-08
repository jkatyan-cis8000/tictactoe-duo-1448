# Service Layer

Business logic for the Tic-Tac-Toe game.

Key functions:
- `apply_move(board, move)` - apply a move and return new board state
- `check_winner(board)` - check for win conditions (rows, columns, diagonals)
- `is_board_full(board)` - check if board is completely filled
- `get_next_player(current)` - switch between X and O
- `create_initial_state()` - create starting game state
- `update_game_state(board, current_player)` - update game state after a move
