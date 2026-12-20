class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        mun = list(set(nums))
        return len(nums) != len(mun)