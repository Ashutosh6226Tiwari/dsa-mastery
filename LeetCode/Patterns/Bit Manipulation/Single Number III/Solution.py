class Solution:
    def singleNumber(self, nums: list[int]) -> list[int]:

        xor = 0 
        for num in nums :
            xor = xor ^ num 

        diff_bit = 1
        while not (diff_bit & xor) :
            diff_bit = diff_bit << 1

        a , b = 0 , 0 
        for n in nums :
            if diff_bit & n :
                a = a ^ n 
            else :
                b = b ^ n
        return [ a,b]

        








        
        