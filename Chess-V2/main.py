import sys
import chess

from utils.get_move import get_move


ENGINE_NAME = "Chess-Ai"
ENGINE_AUTHOR = "Divyansh"
board = chess.Board()


def set_position(parts):
    """Apply a UCI position command to the global board."""
    global board

    if len(parts) < 2:
        return

    if parts[1] == "startpos":
        board = chess.Board()
        move_list_index = 2
        if len(parts) > 3 and parts[2] == "moves":
            move_list_index = 3
        elif len(parts) > 2 and parts[2] == "moves":
            move_list_index = 3
    elif parts[1] == "fen":
        moves_index = None
        for i in range(2, len(parts)):
            if parts[i] == "moves":
                moves_index = i
                break

        fen_parts = parts[2:moves_index] if moves_index is not None else parts[2:]
        if len(fen_parts) != 6:
            return

        try:
            board = chess.Board(" ".join(fen_parts))
        except ValueError:
            return

        move_list_index = moves_index + 1 if moves_index is not None else None
    else:
        return

    if move_list_index is not None:
        for uci in parts[move_list_index:]:
            try:
                move = chess.Move.from_uci(uci)
                if move in board.legal_moves:
                    board.push(move)
            except ValueError:
                break


def handle_go(parts):
    if board.is_game_over(claim_draw=True):
        print("bestmove 0000", flush=True)
        return

    try:
        move = get_move(board,4,board.turn == chess.WHITE)
    except Exception:
        move = None

    if move is None:
        print("bestmove 0000", flush=True)
    else:
        print("bestmove " + str(move), flush=True)


def main():
    global board

    for raw_line in sys.stdin:
        parts = raw_line.strip().split()
        if not parts:
            continue

        command = parts[0]

        if command == "uci":
            print("id name " + ENGINE_NAME, flush=True)
            print("id author " + ENGINE_AUTHOR, flush=True)
            print("uciok", flush=True)

        elif command == "isready":
            print("readyok", flush=True)

        elif command == "ucinewgame":
            board = chess.Board()

        elif command == "position":
            set_position(parts)

        elif command == "go":
            handle_go(parts)

        elif command == "stop":
            print("bestmove 0000", flush=True)

        elif command == "quit":
            break


if __name__ == "__main__":
    main()
