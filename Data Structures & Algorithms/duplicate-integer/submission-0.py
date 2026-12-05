class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        umap = {}
        for num in nums:
            if num in umap:
                return True
            else:
                umap[num] = 1
        return False