import itertools

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = collections.defaultdict(int)
        bucket = [[] for _ in range(len(nums) + 1)]

        for i in nums:
            counter[i] += 1
        
        for freq, num in  counter.items(reverse=True):
            bucket[freq].append(num)


        return list(itertools.chain.from_iterable(bucket))[-k:]
        
            
