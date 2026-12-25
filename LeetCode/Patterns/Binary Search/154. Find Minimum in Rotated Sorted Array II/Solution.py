class Solution:
    def findMin(self, nums: list[int]) -> int:
        l , r = 0 , len (nums)-1

        while l < r :
            m = ( l + r ) // 2
# Minimum is strictly to the right of mid
            if nums[m] > nums[r] :
                l = m + 1
# Minimum is at mid or to its left
            elif nums[m] < nums[r] :
                r = m 
# Duplicate boundary: safely drop only nums[right]
            else :
                r =  r - 1

        return nums[l]      

# time complexity = O ( log n )
# space compelxity = O ( 1 )

