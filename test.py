import chess
import time
import random
from utils import check_victory,piece_square,material_score
board=chess.Board()
# print(board.piece_map().values())
mov="a"
check_victory_main = check_victory.check_victory
piece_square = piece_square.position_score
material_score = material_score.evaluate_material
def get_move(board):
    legal_moves=board.legal_moves
    legal_moves=list(legal_moves)
    dig=random.randint(0,len(legal_moves)-1)
    return str(list(legal_moves)[dig])
    


while mov != "q" and not check_victory_main(board):
    # try:
        
        mov = get_move(board)
        
        board.push_uci(mov)
        print("+++++++++++++++++++++++++++++++++++++++++++++++++++++++++" \
        "++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++")
        print("\r", board)
        print(f"Score using Material is:{material_score(board)}")
        print(f"Score using Table is:\n\tWhite->{piece_square(board)[0]} \n\t Black->{piece_square(board)[1]}")
                
        time.sleep(0.05)
        
    # except:
        # print("Wrong Move")

outcome = check_victory_main(board)
if outcome:
    print(f"\nGame Over: {outcome}")




