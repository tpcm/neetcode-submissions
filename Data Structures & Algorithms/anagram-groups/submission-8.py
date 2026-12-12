class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        if len(strs) == 1:
            return [[strs[0]]]
        
        sort_map = {"".join(sorted(string)): [] for string in strs}
        for string in strs:
                sort_map["".join(sorted(string))].append(string)

        return [group for group in list(sort_map.values())]
        
        
        