class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        n , m = len(board), len(board[0])
        count = set()
        for i in range(n):
            count = set()
            for j in range(m):
                if board[i][j] not in count and board[i][j] != ".":
                    count.add(board[i][j])
                elif board[i][j] == ".":
                    continue
                else:
                    return False
                
        count = set()
        for j in range(n):
            count = set()
            for i in range(m):
                if board[i][j] not in count and board[i][j] != ".":
                    count.add(board[i][j])
                elif board[i][j] == ".":
                    continue
                else:
                    return False
        
        for sqr in range(9):
            count = set()
            for i in range(3):
                for j in range(3):
                    row = (sqr // 3) * 3 + i
                    col = (sqr % 3) * 3 + j
                    if board[row][col] not in count and board[row][col] != ".":
                        count.add(board[row][col])
                    elif board[row][col] == ".":
                        continue
                    else:
                        return False                    


        return True