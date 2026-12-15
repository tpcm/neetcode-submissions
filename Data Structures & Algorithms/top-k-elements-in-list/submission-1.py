class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = [0] * len(nums)
        top_k = set()
        for i in nums:
            count[i-1] += 1
        for _ in range(k):
            top = max(count)
            count.remove(top)
            top_k.add(max(count))
        return top_k
            
            


        