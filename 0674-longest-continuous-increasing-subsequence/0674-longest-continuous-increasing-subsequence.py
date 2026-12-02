class Solution:
    def findLengthOfLCIS(self, nums: list[int]) -> int:
        if not nums:
            return 0
            
        max_len = 1
        curr_len = 1
        
        for i in range(1, len(nums)):
            if nums[i] > nums[i - 1]:
                curr_len += 1
                if curr_len > max_len:
                    max_len = curr_len
            else:
                curr_len = 1
                
        return max_len
