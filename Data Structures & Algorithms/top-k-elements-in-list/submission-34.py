class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = collections.defaultdict(int(0))
        top_k = set()

        for i in nums:
            counter[i] += 1
            print(counter, counter[i])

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
            
