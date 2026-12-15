import itertools

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = collections.defaultdict(int)
        bucket = [[] for _ in range(len(nums) + 1)]

        for i in nums:
            counter[i] += 1
        
        for num, freq in  counter.items():
            bucket[freq].append(num)

        top_k = []
        for i in range(1, k):
            top_k.append(list(bucket.keys())[-i])
        return top_k
        # return list(itertools.chain.from_iterable(bucket))[-k:]
        
            
