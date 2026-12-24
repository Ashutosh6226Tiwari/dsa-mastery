class Solution:
    def isPowerOfTwo(self, n: int) -> bool:

        # zero or negative cannot be power of two 
        if n <= 0 :
            return False 

        current = n 

        # keep dividing by 2 
        while current % 2 == 0:
            current = current // 2 

        # power of reduce to 1 
        if current == 1 :
            return True
        else :
            return False 
        





        