# moves.py - legal moves and applying a move
# A move is (margin, new_value)



try:
    from src.state import is_terminal
except ImportError:
    from state import is_terminal

MARGINS = ["W", "A", "S", "D"]



def legal_moves(state: tuple[int, int, int, int]) -> list[tuple[str, int]]:
    """Return every legal (margin, new_value). There are W+A+S+D of them."""
    moves = []
    for i in range(4):
        for new_value in range(state[i]):   # 0 up to margin - 1
            moves.append((MARGINS[i], new_value))
    return moves



def is_legal(state: tuple[int, int, int, int], move: tuple[str, int]) -> bool:
    """Return True only if move is in legal_moves(state)."""
    return move in legal_moves(state)



def illegal_reason(state: tuple[int, int, int, int], move: tuple[str, int]) -> str:
    """Return the error message for an illegal move, or "" if it is legal."""
    if is_terminal(state):
        return "Game over: no legal move exists."
    if len(move) != 2 or move[0] not in MARGINS:
        return "Error: choose W, A, S or D."
    if type(move[1]) != int:
        return "Error: please enter integers."

    margin, new_value = move
    current = state[MARGINS.index(margin)]
    if current == 0:
        return "Error: no chocolate on that side; choose another side"
    if new_value < 0:
        return "Error: value cannot be negative."
    if new_value >= current: #should seperate the two cases, but this is fine for now 
        return "Error: a cut must reduce that side. Enter a smaller value."
    return ""



def apply_move(state: tuple[int, int, int, int],
               move: tuple[str, int]) -> tuple[int, int, int, int]:
    """Return the new state after applying move.
    Raise ValueError with the error message if the move is illegal."""
    message = illegal_reason(state, move)
    if message != "":
        raise ValueError(message)

    margin, new_value = move
    new_state = list(state)
    new_state[MARGINS.index(margin)] = new_value
    return tuple(new_state)