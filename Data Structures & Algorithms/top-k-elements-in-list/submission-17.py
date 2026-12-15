class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = [0] * max(nums)
        top_k = set()
        for i in nums:
            count[i-1] += 1
            print(count)
        for _ in range(k):
            print(_)
            top = nums[max(count)]+1
            print(top)
            count.remove(top-1)
            print(count)
            top_k.add(top)
        return list(top_k)
            
