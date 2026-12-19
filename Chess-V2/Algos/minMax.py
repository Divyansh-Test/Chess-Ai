
from utils.evaluvate_score import evaluvate_final_score
from utils.check_victory import check_victory

white_best_move = None
black_best_move = None
nodes = 0


def alpha_beta(board, depth, alpha, beta, maximizing_player, original_depth,move):
    global nodes
    global white_best_move, black_best_move

    nodes += 1

    if depth == 0 or check_victory(board):
        return evaluvate_final_score(board, maximizing_player,move)

    if maximizing_player:
        max_eval = float("-inf")

        for move in board.legal_moves:
            board.push(move)
            eval_val = alpha_beta(
                board, depth - 1, alpha, beta, False, original_depth,move
            )
            board.pop()

            if eval_val > max_eval:
                max_eval = eval_val

                if depth == original_depth:
                    white_best_move = move

            alpha = max(alpha, eval_val)

            if beta <= alpha:
                break

        return max_eval

    else:
        min_eval = float("inf")

        for move in board.legal_moves:
            board.push(move)
            eval_val = alpha_beta(
                board, depth - 1, alpha, beta, True, original_depth,move
            )
            board.pop()

            if eval_val < min_eval:
                min_eval = eval_val

                if depth == original_depth:
                    black_best_move = move

            beta = min(beta, eval_val)

            if beta <= alpha:
                break

        return min_eval


def minimax(board, depth, alpha, beta, maximizing_player):
    global white_best_move, black_best_move, nodes

    white_best_move = None
    black_best_move = None
    nodes = 0

    alpha_beta(board, depth, alpha, beta, maximizing_player, depth,move=None)

    print(f"Total no. of Nodes Visited: {nodes}")

    if maximizing_player:
        return white_best_move

    return black_best_move
