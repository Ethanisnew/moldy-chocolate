# Member 3 - Caleighia Walters
# Input and Validation for Moldy Chocolate

# Import functions from Carlos's files

try:
    from src.state import make_state, is_terminal
    from src.moves import MARGINS, illegal_reason

except ImportError:
    from state import make_state, is_terminal
    from moves import MARGINS, illegal_reason


# Function to accept a valid integer
def get_integer(message):

    while True:
        try:
            number = int(input(message))
            return number

        except ValueError:
            print("Error: Please enter a valid integer.")


# Function to set up the chocolate bar
def get_game_setup():

    # Get the number of rows and columns
    while True:
        rows = get_integer("Enter number of rows: ")
        columns = get_integer("Enter number of columns: ")

        if rows >= 1 and columns >= 1:
            break
        else:
            print("Error: Bar dimensions must be positive integers.")

    # Get the spoiled square's position
    while True:
        spoiled_row = get_integer("Enter spoiled square row: ")
        spoiled_column = get_integer("Enter spoiled square column: ")

        try:
            state = make_state(rows, columns, spoiled_row, spoiled_column)
            return state

        except ValueError as error:
            print(error)

    

# Function to accept and validate the human player's move
def get_human_move(state):

    # Check whether the game has ended
    if is_terminal(state):
        print("Game over: no legal move exists.")
        return None

    while True:

        # Ask which side the player wants to cut
        margin = input("Choose side to cut (W/A/S/D): ").strip().upper()

        if margin == "":
            continue

        # Check that the selected margin exists
        if margin not in MARGINS:
            print("Error: Choose W, A, S or D.")
            continue

        # Get the current value of the selected margin
        current_value = state[MARGINS.index(margin)]

        # Check that chocolate exists on that side
        if current_value == 0:
            print("Error: No chocolate on that side.")
            continue

        # Ask for the new margin value
        new_value = get_integer("Enter the new margin value: ")
        print()

        # Create the player's move
        move = (margin, new_value)

        # Use Carlos's function to validate the move
        error = illegal_reason(state, move)

        if error == "":
            return move
        else:
            print(error)

# Temporary test
if __name__ == "__main__":
    state = get_game_setup()
    print("Starting WASD state:", state)\
    
    if not is_terminal(state):
        move = get_human_move(state)
        print("Valid human move:", move)
    else:
        print("Game over: no legal move exists.")