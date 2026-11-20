import chess
weight={
     
    "P": 100,    # Pawn
    "N": 320,    # Knight
    "B": 330,    # Bishop
    "R": 500,    # Rook
    "Q": 900,    # Queen
    "K": 20000   # King
}

def evaluate_material(board):
    white_score = 0
    black_score = 0

    for piece in board.piece_map().values():
        value = weight[piece.symbol().upper()]

        if piece.color == chess.WHITE:
            white_score += value
        else:
            black_score += value

    return white_score - black_score