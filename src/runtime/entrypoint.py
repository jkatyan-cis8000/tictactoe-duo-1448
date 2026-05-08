# Runtime layer entry point
from ..runtime import TicTacToeGame
from ..ui import display_board, get_user_input, display_game_over, display_invalid_move


def main():
    """Main entry point for the Tic-Tac-Toe game."""
    game = TicTacToeGame()
    
    print("Welcome to Tic-Tac-Toe!")
    print("Players take turns placing X or O on a 3x3 grid.")
    print("Enter row and column numbers (0-2) to make your move.\n")
    
    while not game.is_game_over():
        current_player = game.get_current_player().symbol
        print(f"\nPlayer {current_player}'s turn:")
        display_board(game.get_board())
        
        result = get_user_input(current_player)
        
        if not result.success:
            print(f"\n{result.error}\n")
            if result.error == "Input cancelled":
                print("Game ended due to input error.")
                break
            continue
        
        if not game.make_move(result.row, result.col):
            display_invalid_move()
            continue
    
    display_board(game.get_board())
    display_game_over(game.state)


if __name__ == "__main__":
    main()
