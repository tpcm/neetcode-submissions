class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = collections.defaultdict(list)
        bucket = [[] for _ in range(len(nums) + 1)]

        for i in nums:
            counter[i] += 1
        
        for j in range(k):
            bucket[j] = [val[0] for val in counter.items() if val[1]==j]


        return list(itertools.chain.from_iterable(bucket))[-k:]
        

            
        
        # for j in range(k):
        #     top = max(counter, key=counter.get)
        #     counter[top] = 0
        #     top_k.add(top)
        # return list(top_k)



        for j in range(k):
            print(j)
            top = count.index(max(count))
            print(top)
            count[top] = 0
            print(count)
            top_k.add(top)
        return list(top_k)
            
