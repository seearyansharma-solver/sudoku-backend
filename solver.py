def solve(board):
    def is_valid(row,col, num):
        if num in board[row]:
            return False
            
        if num in [board[r][col] for r in range(9)]:
            return False
            
        br,bc = (row//3)*3, (col//3)*3
        for r in range(br,br+3):
            for c in range(bc, bc+3):
                if board[r][c] == num:
                    return False
        
        return True
    
    def backtrack():
        for r in range(9):
            for c in range(9):
                if board[r][c] == 0:
                    for num in range(1,10):
                        if is_valid(r,c,num):
                            board[r][c] = num
                            if backtrack():
                                return True
                            board[r][c] = 0
                    return False
        return True
        
    backtrack()
    return board