class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        remainder_map = {target-x :x for x in nums}
        first_ind = None
        for i in range(len(nums)):
            if nums[i] in remainder_map:
                if first_ind is None:
                    first_ind = i
                else:
                    j = nums.index(remainder_map[nums[i]+1])
        return [i, j]
        




        