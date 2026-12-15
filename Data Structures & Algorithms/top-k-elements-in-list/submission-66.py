import itertools

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = collections.defaultdict(int)
        bucket = [[] for _ in range(len(nums) + 1)]

        for i in nums:
            counter[i] += 1
        
        for num, freq in  counter.items():
            bucket[freq].append(num)

        # top_k = []
        # for i in range(len(bucket) - 1, 0, -1):
        #     # print(bucket[i])
        #     top_k.extend(bucket[i])
        #     if len(top_k) >= k:
        #         return top_k[:k]
        # return list(itertools.chain.from_iterable(bucket))[-k:]
        return list(itertools.islice(
            itertools.chain.from_iterable(reversed(bucket)), k
        ))
        
            
