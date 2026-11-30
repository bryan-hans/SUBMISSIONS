class Solution:
    def search(self, nums: List[int], target: int) -> int:

        # Find min_index
        l, r = 0, len(nums) - 1 

        while l < r: 
            m = (l + r) // 2 

            if nums[m] <= nums[r]: 
                r = m 
            else:
                l = m + 1 
            
        min_index = l 

        # Determine which side we are working on 
        if min_index == 0: 
            l, r = 0, len(nums) - 1
        elif target >= nums[0] and target <= nums[min_index - 1]:
            l, r = 0, min_index - 1 
        else:
            l, r = min_index, len(nums) - 1 
        
        # Do binary search on side found 
        while l <= r:
            m = (l + r) // 2

            if nums[m] == target:
                return m
            elif target > nums[m]:
                l = m + 1
            else:
                r = m - 1
        return -1
