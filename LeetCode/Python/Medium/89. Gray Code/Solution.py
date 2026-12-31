class Solution:
    def grayCode(self, n: int) -> list[int]:
        result = []

        for i in range (1 << n) :
            result.append(i ^ (i >> 1))

        return result 

# 1 << n == 2**n
# formula for gray code = i ^ (i >> 1)   
"""convert each integer into gray code value
   har bit of right shift kar deta hai """

# time complexity = O(2^n)

        