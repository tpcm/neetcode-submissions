import itertools

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = collections.defaultdict(int)
        bucket = [[] for _ in range(len(nums) + 1)]

        for i in nums:
            counter[i] += 1
        
        for j in range(len(bucket)):
            bucket[j] = [val[0] for val in counter.items() if val[1]==j]


        return list(itertools.chain.from_iterable(bucket))[-k:]
        
            
