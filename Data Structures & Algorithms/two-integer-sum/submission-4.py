class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for idx, val in enumerate(nums):
            # val + diff = target => diff = target - val
            diff = target - val
            if diff in seen:
                return [seen[diff], idx]
            else:
                seen[val] = idx
        return