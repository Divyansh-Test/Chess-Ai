import chess

def check_victory(board=None):
    b = board if board is not None else globals().get("board")
    if b.is_checkmate():
        winner = "Black" if b.turn == chess.WHITE else "White"
        return f"Checkmate ({winner} wins)"
    if b.is_stalemate():
        return "Stalemate"
    if b.is_insufficient_material():
        return "Draw by Insufficient Material"
    if b.can_claim_fifty_moves() or b.is_seventyfive_moves():
        return "Draw by Fifty-Move Rule"
    if b.can_claim_threefold_repetition() or b.is_fivefold_repetition():
        return "Draw by Threefold Repetition"
    return None