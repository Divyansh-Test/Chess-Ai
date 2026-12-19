from utils.piece_square import position_score
from utils.material_score import evaluate_material
from utils.check_score import check_score

def evaluvate_final_score(board,maximizing_player,move):
    white,black= position_score(board)
    material_score=evaluate_material(board)
    Check_mar=check_score(board) # Added the additional marks if check is given.
    if maximizing_player:
        # print("The Total Evaluvation Score is:",white+Check_mar+(material_score)*100)
        return white+Check_mar*1.5+(material_score)
    else:
        # print("The Total Evaluvation Score is:",(black+Check_mar)+(material_score)*100)
        return -(black+Check_mar*1.5)+(material_score)
