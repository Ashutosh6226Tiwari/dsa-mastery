class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        if n <= 0 :
            return False 

        current = n 

        while current % 2 == 0:
            current = current // 2 

        if current == 1 :
            return True
        
        else :
            return False 





        