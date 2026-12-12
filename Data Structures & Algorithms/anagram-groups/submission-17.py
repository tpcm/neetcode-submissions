class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        if len(strs) == 1:
            return [[strs[0]]]
        
        sort_map = {"".join(set(string)): [] for string in strs}
        for string in strs:
            sort_map["".join(set(string))].append(string)

        return list(sort_map.values())
        


        
        