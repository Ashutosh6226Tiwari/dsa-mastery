class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        seen = {}
        for i , n in enumerate(nums):
            if n in seen  :
                if i - seen[n] <= k:
                    return True 
            seen[n] = i

        return False 

# time complexity = O(n)
# space complexity = O(n)