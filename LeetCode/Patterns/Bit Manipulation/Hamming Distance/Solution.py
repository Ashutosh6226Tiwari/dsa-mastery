class Solution:
    def hammingDistance(self, x: int, y: int) -> int:
        diff_bits = x ^ y
        counter = 0 

        while diff_bits != 0 :
            diff_bits = diff_bits & (diff_bits - 1)
            counter += 1
        
        return counter






        