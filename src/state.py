# state.py - building and checking the game state (W, A, S, D)


def make_state(m: int, n: int, r: int, c: int) -> tuple[int, int, int, int]:
    """Return (W, A, S, D). Raise ValueError if the setup is invalid."""
    for value in (m, n, r, c):
        if type(value) != int:
            raise ValueError("Error: please enter integers.")
    if m < 1 or n < 1:
        raise ValueError("Error: bar dimensions must be positive integers.")
    if r < 1 or r > m or c < 1 or c > n:
        raise ValueError("Error: spoiled square (" + str(r) + "," + str(c) + ") is outside the " + str(m) + "x" + str(n) + " bar.")

    W = r - 1
    S = m - r
    A = c - 1
    D = n - c
    return (W, A, S, D)


def is_terminal(state: tuple[int, int, int, int]) -> bool:
    """Return True only if state == (0, 0, 0, 0)."""
    return state == (0, 0, 0, 0)