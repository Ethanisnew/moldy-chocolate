# Member 4 | Adalrico Clarke 
# CLI for the project(gui soon?)

# for print statements
SIDE_NAMES = {"W": "top", "A": "left", "S": "bottom", "D": "right"}

def show_state(state):
    W, A, S, D = state

    # the bar is the spoiled square plus the margins around it
    rows = W + 1 + S
    columns = A + 1 + D

    print()
    print("Current bar (" + str(rows) + " x " + str(columns) + "):")
    print()

    for r in range(rows):
        line = ""
        for c in range(columns):
            # the spoiled square is always at row W and column A
            if r == W and c == A:
                line = line + "[X]"
            else:
                line = line + "[#]"
        print(line)

    print()
    print("[X] = spoiled square    [#] = chocolate")
    print("Margins -> W:", W, "A:", A, "S:", S, "D:", D)
    print()

def show_move(player, move):
    margin, new_value = move
    print()
    print()
    print("========================================")
    print(player, "cut the", SIDE_NAMES[margin], "side ("+ margin + ") down to", new_value)


def show_game_over(loser):                                                    
    print("Game over!")
    print()
    print("Only the spoiled square is left.")
    print(loser, "loses!")


# Temp test
# if __name__ == "__main__":
#     show_state((2, 3, 1, 4))
#     show_move("Player 1", ("W", 1))
#     show_state((1, 1, 1, 3))
#     show_game_over("Player 2")







