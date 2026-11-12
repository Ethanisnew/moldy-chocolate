# Member 3 - Caleighia Walters
# Game Loop and Turn Management
import os
# Import functions from the other project files
try:
    from src.cli import get_game_setup, get_human_move
    from src.state import is_terminal
    from src.moves import apply_move
    from src.strategy import computer_move
    from src.display import show_state, show_move, show_game_over

except ImportError:
    from cli import get_game_setup, get_human_move
    from state import is_terminal
    from moves import apply_move
    from strategy import computer_move
    from display import show_state, show_move, show_game_over


# Function to control the game
def play_game():

    # Create the initial chocolate state
    state = get_game_setup()
    os.system('cls' if os.name == 'nt' else 'clear')#cleans up the display

    # The human plays first
    current_player = "Human"

    # Keep playing until only the spoiled square remains
    while not is_terminal(state):

        # Temporary display until Member 4 finishes display.py
        #print("\nCurrent WASD state:", state)
        show_state(state)

        if current_player == "Human":

            # Get the human player's move
            print("========================================")
            move = get_human_move(state)
            os.system('cls' if os.name == 'nt' else 'clear')#cleans up the display
            show_move("Human", move)

        else:

            # Get the computer's move
            move = computer_move(state)
            #print("Computer chose:", move)
            show_move("Computer", move)

        # Apply the selected move
        state = apply_move(state, move)

        # Switch to the next player
        if current_player == "Human":
            current_player = "Computer"
        else:
            current_player = "Human"

    # The player whose turn it is at the terminal state loses
    print()
    #print("\nGame over!")
    #print(current_player, "loses!")
    show_game_over(current_player)


# Start the game
if __name__ == "__main__":
    play_game()