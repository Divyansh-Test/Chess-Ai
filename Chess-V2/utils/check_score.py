def check_score(board):
    if board.is_checkmate():
        return 50
    return 0