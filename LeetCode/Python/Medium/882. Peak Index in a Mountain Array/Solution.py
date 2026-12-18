class Solution:
    def peakIndexInMountainArray(self, arr: list[int]) -> int:
        l , r = 0 , len (arr ) - 1
        while l < r :
            mid = ( l + r ) // 2

            if arr[ mid ] > arr[mid +1 ]:
                r = mid 
            
            else :
                l = mid +1 
        
        return r

# time complexity = O(log n )
# space complexity = O(1)






















    
        