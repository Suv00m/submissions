class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        mun = list(set(nums))
        ans = len(nums) != len(mun)
        return ans