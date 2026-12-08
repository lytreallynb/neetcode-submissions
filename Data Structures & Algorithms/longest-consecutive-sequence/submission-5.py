class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # exactly 1 greater, no sequence (remove duplicates)
        # O(n)

        # empty case
        if len(nums) == 0:
            return 0

        ans = set()
        n = len(ans)
        result = 1

        for num in nums:
            if num not in ans:
                ans.add(num)

        for num in ans:
            if num - 1 not in ans:
                count = 1
                while num + count in ans:
                    count += 1
                    result = max(result, count)

        # when sequence breaks, how O(n)

        return result

