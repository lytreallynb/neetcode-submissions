class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # edge case没考虑完全，两个0，那全为0   
        zero_count = nums.count(0)
        if zero_count >= 2:
            return [0] * len(nums)

        total = 1
        for num in nums:
            if num != 0:
                total *= num
        
        ans = []
        for i in range(len(nums)):
            if zero_count == 1:
                if nums[i] == 0:
                    ans.append(total)
                else:
                    ans.append(0)
            else:
                ans.append(total // nums[i])
        
        return ans