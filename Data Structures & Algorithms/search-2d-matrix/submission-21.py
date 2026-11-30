class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows, cols = len(matrix), len(matrix[0])
        top, bot = 0, rows - 1 

        # Find which row we are working in 
        while top <= bot:
            m = (top + bot) // 2 

            if target < matrix[m][0]:
                bot = m - 1 
            elif target > matrix[m][-1]:
                top = m + 1 
            else:
                break
        
        if not (top <= bot):
            return False
        
        l, r = 0, cols - 1

        # Do binary search on given row
        while l <= r:
            middle = (l + r) // 2
            
            if target > matrix[middle][l]:
                l = m + 1 
            elif target < matrix[middle][r]:
                r = m - 1
            else:
                return True
        return False

            
        
            



        


