# Config layer - constants and settings
from ..types import Player

# Game constants
BOARD_SIZE = 3
EMPTY_SYMBOL = None
PLAYER_X = Player(symbol='X')
PLAYER_O = Player(symbol='O')

# UI constants
PROMPT_PREFIX = "Player "
ROW_PROMPT = "Enter row (0-2): "
COL_PROMPT = "Enter column (0-2): "
INVALID_INPUT = "Invalid input. Please enter numbers 0-2."
CELL_TAKEN = "Cell already taken. Try again."
