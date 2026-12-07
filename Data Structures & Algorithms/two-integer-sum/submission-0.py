class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        remainder_map = {target-x :x for x in nums}
        for i in range(len(nums)):
            if nums[i] in remainder_map:
                j = nums.index(remainder_map[nums[i]])
                if i < j:
                    return [i, j]
                return [j, i]


        