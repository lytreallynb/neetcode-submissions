class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # exactly 1 greater, no sequence (remove duplicates)
        # O(n)

        # empty case
        if len(nums) == 0:
            return 0

        ans = set()
        for num in nums:
            if num not in ans:
                ans.add(num)
        
        new_nums = sorted(ans)
        n = len(new_nums)
        count = 1
        result = 1

        for i in range(1, n):
            if new_nums[i] - new_nums[i - 1] == 1:
                count += 1
                result = max(result, count)
            else:
                count = 1

        # when sequence breaks, how O(n)


        return result

