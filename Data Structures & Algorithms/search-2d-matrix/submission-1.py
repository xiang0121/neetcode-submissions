class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m, n = len(matrix), len(matrix[0])

        l, r = 0, m-1
        while l <= r:
            row = (l + r) // 2
            if matrix[row][0] > target:
                r = row - 1
            elif matrix[row][0] < target:
                l = row + 1
            else:
                return True
        
        row = (l + r) // 2
        l, r = 0, n-1
        while l <= r:
            col = (l + r) // 2 
            if matrix[row][col] > target:
                r = col - 1
            elif matrix[row][col] < target:
                l = col + 1
            else:
                return True
        return False