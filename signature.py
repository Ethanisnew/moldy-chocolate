# state.py
def make_state(m: int, n: int, r: int, c: int) -> tuple[int, int, int, int]:
    Return (W, A, S, D).
    # Raise ValueError with the message from §5 if setup is invalid.

def is_terminal(state: tuple[int, int, int, int]) -> bool:
    # Return True iff state == (0, 0, 0, 0).

# moves.py
def legal_moves(state: tuple[int, int, int, int]) -> list[tuple[str, int]]:
    # Return every (margin, new_value) satisfying §3.

def is_legal(state: tuple[int, int, int, int], move: tuple[str, int]) -> bool:
    
    # Return True iff move is in legal_moves(state).
    

def apply_move(state: tuple[int, int, int, int],
               move: tuple[str, int]) -> tuple[int, int, int, int]:
    """
    Return the new state after applying move.
    Raise ValueError with the message from §5 if move is illegal.
    """