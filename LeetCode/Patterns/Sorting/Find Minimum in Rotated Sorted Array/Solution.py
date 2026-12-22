class Solution:
    def findMin(self, nums: list[int]) -> int:
        l , r = 0 , len ( nums ) - 1
        res = nums[0]

    # loop run until both pointer meet each other 
        while l < r : 
            m = (l + r ) // 2

    # minimum is at right position         
            if nums[m] > nums[r]:
                l = m + 1 

    # minimum is at left position or mid itself 
            elif nums[m] <= nums[r] :
                r = m  

        return nums[l]

# time complexity = O( log n )
# space complexity = O ( 1 )  


""" or can use res

        l ,  r = 0 , len(nums) - 1
        res = nums[0]

        while l < r :
            m = ( l + r ) // 2
            
            if nums[m] > nums[r]:
                l = m + 1 

            else :
                r = m 
                res = min ( res , nums[r])
            
        return res 
"""




            





