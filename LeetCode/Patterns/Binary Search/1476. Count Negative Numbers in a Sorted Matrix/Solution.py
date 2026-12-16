class Solution:
    def countNegatives(self, grid: list[list[int]]) -> int:
        count = 0
        n = len(grid[0])
        
        for row in grid :
            left = 0
            right = n - 1

            while left <= right :
                mid=(left+right)//2
                if row[mid ] <0:
                    right = mid-1

                elif row[mid]>=0:
                    left = mid +1
                
            count+=(n-left)

        return count 






        