class Solution:
    def hammingDistance(self, x: int, y: int) -> int:

        # 1 bit mark when it is different 
        xor_value = x ^ y
        count = 0 

        # remove the right most bit at a time 
        while xor_value != 0 :
            xor_value = xor_value & (xor_value - 1)
            count += 1
        
        return count

# time complexity = O(1)


        