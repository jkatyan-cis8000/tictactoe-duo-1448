"""Tests for draw game scenario."""
import builtins
from unittest.mock import patch

from src.runtime.entrypoint import main
from src.runtime import TicTacToeGame



def test_draw_game():
    """Test a complete draw game where board fills with no winner."""
    # Draw game sequence: X(0,0), O(1,1), X(2,2), O(0,1), X(1,0), O(1,2), X(0,2), O(2,0), X(2,1)
    draw_moves = [
        '0 0',  # X
        '1 1',  # O
        '2 2',  # X
        '0 1',  # O
        '1 0',  # X
        '1 2',  # O
        '0 2',  # X
        '2 0',  # O
        '2 1',  # X - board full, draw
    ]

    game = TicTacToeGame()
    for move_str in draw_moves:
        parts = move_str.split()
        game.make_move(int(parts[0]), int(parts[1]))

    board = game.get_board()
    assert all(cell.value is not None for row in board.cells for cell in row), "Board should be full"
    assert game.get_winner() is None, "No winner should be detected"
    assert game.is_game_over(), "Game should be over"

    # Count moves
    x_count = sum(1 for row in board.cells for c in row if c.value == "X")
    o_count = sum(1 for row in board.cells for c in row if c.value == "O")
    assert x_count == 5, f"X should have 5 moves, got {x_count}"
    assert o_count == 4, f"O should have 4 moves, got {o_count}"


def test_entrypoint_eof_handling():
    """Test that entrypoint exits gracefully on EOF instead of infinite loop."""
    import sys
    from io import StringIO

    # Simulate EOF by providing no input
    old_stdin = sys.stdin
    sys.stdin = StringIO('')

    # Capture output
    old_stdout = sys.stdout
    sys.stdout = StringIO()

    # Patch input to raise EOFError
    with patch.object(builtins, 'input', side_effect=EOFError):
        try:
            main()
        except SystemExit:
            pass  # Expected after EOF handling

    output = sys.stdout.getvalue()
    sys.stdout = old_stdout
    sys.stdin = old_stdin

    # Verify output contains expected messages
    assert 'Input cancelled' in output or 'Game ended' in output, "Should handle input cancellation"
