class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        x = 1

        while x < n :
            x = x*2
        
        return x == n
        
# "" bit concept ""

        # if n <= 0:
        #     return False 

        # lowest_bit_cleaned = n & (n-1)

        # return lowest_bit_cleaned == 0

"""
            n     = 8   ->  1 0 0 0
            n - 1 = 7   ->  0 1 1 1
            -----------------------
            AND         ->  0 0 0 0   (== 0  -> True)    

"""

        