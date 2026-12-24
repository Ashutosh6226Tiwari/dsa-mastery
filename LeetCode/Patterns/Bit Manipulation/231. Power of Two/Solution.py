class Solution:
    def isPowerOfTwo(self, n: int) -> bool:

        # if n <= 0 :
        #     return False 

        # current = n 

        # # keep dividing by 2 
        # while current % 2 == 0:
        #     current = current // 2 

        # # power of reduce to 1 
        # if current == 1 :
        #     return True
        # else :
        #     return False 
        
# "" bit concept ""

        if n <= 0:
            return False 

        lowest_bit_cleaned = n & (n-1)
        return lowest_bit_cleaned == 0

"""
            n     = 8   ->  1 0 0 0
            n - 1 = 7   ->  0 1 1 1
            -----------------------
            AND         ->  0 0 0 0   (== 0  -> True)    

"""

        