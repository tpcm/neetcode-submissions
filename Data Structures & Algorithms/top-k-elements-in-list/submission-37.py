class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = collections.defaultdict(int)
        top_k = set()

        for i in nums:
            counter[i] += 1
            print(counter)
        
        for j in range(k):
            print(j)
            top = max(counter, key=x.get)
            print(top)
            counter[top] = 0
            print(count)
            top_k.add(top)
        return list(top_k)


        # for i in nums:
        #     count[i] += 1
        #     print(count)
        # # count = count[1:]
        # print(count)
        # for j in range(k):
        #     print(j)
        #     top = count.index(max(count))
        #     print(top)
        #     count[top] = 0
        #     print(count)
        #     top_k.add(top)
        # return list(top_k)
            
