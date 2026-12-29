class Solution:
    def reverseBits(self, n: int) -> int:
        result = 0 

        for i in range (32):
            bit = n & 1                             # extract the right most bit 
            result = (result << 1) | bit            # shift left and insert bit 
            n = n >> 1                              #  remove the processed bit 
        
        return result 

""" and se pata lage ga bit kya hai 
    or se vo bit add ho jae ga 
    << ye left shift
    >> ye right shift 
"""        

# time complexity = O(1)  because the loop always run 32 times
# space complexity = O(1)


        