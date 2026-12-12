class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        if len(strs) == 1:
            return [[strs[0]]]
        
        sort_map = collections.defaultdict(list)
        for s in strs:
            sort_map["".join(sorted(s))].append(s)

        return list(sort_map.values())
        


        
        