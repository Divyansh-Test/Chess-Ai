from Algos.minMax import minimax
def get_move(board,depth,white):
    mov=minimax(board,depth,-100000,100000,white)
    
    return mov
    
