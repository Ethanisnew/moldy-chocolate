# strategy.py - the computer's move



try:
    from src.state import is_terminal
    from src.moves import MARGINS
except ImportError:
    from state import is_terminal
    from moves import MARGINS



def nim_sum(state: tuple[int, int, int, int]) -> int:
    """XOR of the four margins."""
    return state[0] ^ state[1] ^ state[2] ^ state[3]



def computer_move(state: tuple[int, int, int, int]):
    """Return the computer's move (margin, new_value), or None at (0,0,0,0)."""
    if is_terminal(state):
        return None

    x = nim_sum(state)

    if x != 0:
        # winning position: first margin H where (H ^ X) < H, shrink it to H ^ X
        for i in range(4):
            h = state[i]
            if (h ^ x) < h:
                return (MARGINS[i], h ^ x)

    # losing position: shrink the first margin above 0 down to 0
    for i in range(4):
        if state[i] > 0:
            return (MARGINS[i], 0)
    return None
