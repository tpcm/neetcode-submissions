from functools import reduce
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # remainder_map = {target-x :x for x in nums}
        # first_ind = None
        # for i in range(len(nums)):
        #     if nums[i] in remainder_map:
        #         if first_ind is None:
        #             first_ind = i
        #         # else:
        # j = nums.index(remainder_map[nums[i]])
        # return [i, j]
        # remainder_map = dict()
        # for i in range(len(nums)):
        #     if len(remainder_map) > 0:
        #         if nums[i] in remainder_map:
        #             return [remainder_map[nums[i]], i]
        #     remainder_map[target - nums[i]] = ihoww
        
        return list(reduce(lambda x, y: x + y == target, nums))





        