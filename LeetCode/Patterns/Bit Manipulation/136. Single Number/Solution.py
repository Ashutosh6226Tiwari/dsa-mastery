class Solution:
    def singleNumber(self, nums: list[int]) -> int:

        unique_number = 0 

        for number in nums :
            unique_number = unique_number ^ number 

        return unique_number 

# time complexity = O (n)
# space complexity = O (1)

# n & (n-1) - remove the right most one 


        