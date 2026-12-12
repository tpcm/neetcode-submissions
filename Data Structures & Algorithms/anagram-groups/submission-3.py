class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        if len(strs) == 1:
            return [[strs[0]]]
        
        sort_map = {}
        for string in strs:


            if sort_map[sorted(string.split()).join("")]:
                sort_map[sorted(string.split()).join("")].append(string)
            else:
                sort_map[sorted(string.split()).join("")] = [string]

        return [group for group in list(sort_map.values())]
        
        
        