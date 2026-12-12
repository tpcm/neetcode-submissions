class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:        
        # sort_map = collections.defaultdict(list)
        # for s in strs:
        #     sort_map["".join(sorted(s))].append(s)

        # return list(sort_map.values())
        
        sort_map = collections.defaultdict(list)
        for s in strs:
            count = [0] * 26

            for char in s:
                count[ord(char) - ord("a")] += 1

            sort_map[tuple(count)].append(s)
        return list(sort_map.values())


        
        