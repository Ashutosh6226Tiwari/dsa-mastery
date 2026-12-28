class Solution:
    def singleNumber(self, nums: list[int]) -> int:

        unique_number = 0 

        for number in nums :
            unique_number = unique_number ^ number 

        return unique_number 

# time complexity = O (n)
# space complexity = O (1)

# n & (n-1) - remove the right most one 

""" 
do baar dublicate aata hai to xor se kaam chal jata hai 

        nums = [2, 2, 2, 3] (Expected: 3)

        0 ^ 2 = 2

        2 ^ 2 = 0

        0 ^ 2 = 2  ← 3rd 2 cancel nahi hua!

        2 ^ 3 = 1  ← returns 1 (galat)

"""

        