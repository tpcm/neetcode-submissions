class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = [0] * (max(nums) + 1)
        top_k = set()
        for i in range(len(nums)):
            count[i] += 1
            print(count)
        count = count[1:]
        print(count)
        for _ in range(k):
            print(_)
            top = nums[max(count)]
            print(top)
            count.remove(top)
            print(count)
            top_k.add(top)
        return list(top_k)
            
