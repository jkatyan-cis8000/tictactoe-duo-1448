# Types layer - pure type definitions
from dataclasses import dataclass
from typing import Literal, Optional


@dataclass(frozen=True)
class Cell:
    """Represents a single cell in the board."""
    value: Optional[Literal['X', 'O']] = None


@dataclass(frozen=True)
class Board:
    """Represents the 3x3 game board."""
    cells: tuple[tuple[Cell, Cell, Cell], tuple[Cell, Cell, Cell], tuple[Cell, Cell, Cell]]

    @classmethod
    def empty(cls) -> 'Board':
        """Create an empty 3x3 board."""
        empty_row = (Cell(), Cell(), Cell())
        return cls(cells=(empty_row, empty_row, empty_row))


@dataclass(frozen=True)
class Player:
    """Represents a player."""
    symbol: Literal['X', 'O']


@dataclass(frozen=True)
class Move:
    """Represents a player's move."""
    player: Player
    row: int
    col: int

    def __post_init__(self):
        if not (0 <= self.row <= 2):
            raise ValueError(f"Row must be 0-2, got {self.row}")
        if not (0 <= self.col <= 2):
            raise ValueError(f"Col must be 0-2, got {self.col}")


@dataclass(frozen=True)
class GameState:
    """Represents the current state of the game."""
    board: Board
    current_player: Player
    game_over: bool = False
    winner: Optional[Literal['X', 'O']] = None


@dataclass(frozen=True)
class ParseResult:
    """Result of parsing user input."""
    success: bool
    row: Optional[int] = None
    col: Optional[int] = None
    error: Optional[str] = None
