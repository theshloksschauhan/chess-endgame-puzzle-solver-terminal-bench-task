# File: tests/test_output.py
import pytest
import chess

def test_solution_format_and_checkmate():
    """
    Test that solution.out exists, is non-empty, and the moves lead to checkmate.
    """
    try:
        with open("solution.out") as f:
            moves = f.read().strip().split()
    except FileNotFoundError:
        pytest.fail("solution.out not found. The solution script did not produce output.")
    assert moves, "No moves written to solution.out"
    
    board = chess.Board()
    # Load initial puzzle position from file
    with open("puzzle.fen") as f:
        fen = f.read().strip()
    board.set_fen(fen)
    
    # Apply each move in SAN
    for move_san in moves:
        try:
            move = board.parse_san(move_san)
        except ValueError:
            pytest.fail(f"Invalid move notation: {move_san}")
        board.push(move)
    
    # After all moves, black should be checkmated
    assert board.is_checkmate(), f"Position after moves {moves} is not checkmate"
