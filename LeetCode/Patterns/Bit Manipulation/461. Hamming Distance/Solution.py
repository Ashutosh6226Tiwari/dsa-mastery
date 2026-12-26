class Solution:
    def hammingDistance(self, x: int, y: int) -> int:

        # 1 bit mark when it is different 
        diff_bits = x ^ y
        counter = 0 

        # remove the right most bit at a time 
        while diff_bits != 0 :
            diff_bits = diff_bits & (diff_bits - 1)
            counter += 1
        
        return counter






        