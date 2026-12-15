class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = [0] * (max(nums) + 1)
        top_k = set()
        for i in nums:
            count[i] += 1
            print(count)
        # count = count[1:]
        print(count)
        for j in range(k):
            print(j)
            top = count.index(max(count))
            print(top)
            count = count[:top] + count[top+1:]
            print(count)
            top_k.add(top)
        return list(top_k)
            
