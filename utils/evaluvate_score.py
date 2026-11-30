from utils.piece_square import position_score
from utils.material_score import evaluate_material

def evaluvate_final_score(board,maximizing_player):
    white,black= position_score(board)
    material_score=evaluate_material(board)
    if maximizing_player:
        return white+(material_score)*100
    else:
        return -(black)+(material_score)*100
