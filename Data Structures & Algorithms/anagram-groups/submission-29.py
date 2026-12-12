class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:        
        # sort_map = collections.defaultdict(list)
        # for s in strs:
        #     sort_map["".join(sorted(s))].append(s)

        # return list(sort_map.values())
        
        sort_map = collections.defaultdict(list)
        for s in strs:
            sort_map[ord(s)].append(s)
        return list(sort_map.values())


        
        