class Solution:
    def findPeakElement(self, nums: list[int]) -> int:
        l , r = 0 , len (nums)-1
        while l < r:
            mid = ( l + r ) // 2
            # mid = l + ((r - l) // 2 )      another way to find mid , that sure no over flow 

            if nums[mid] > nums[mid+1]:
                r = mid
            
            else :
                l = mid + 1

        return l 

# time complexity = O(log n )
# space complexity = O(1) 

         