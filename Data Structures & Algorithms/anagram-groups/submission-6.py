class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        if len(strs) == 1:
            return [[strs[0]]]
        
        sort_map = {}
        for string in strs:


            if sort_map.get("".join(sorted(string.split())), None):
                sort_map["".join(sorted(string.split()))].append(string)
            else:
                sort_map["".join(sorted(string.split()))] = [string]

        return [group for group in list(sort_map.values())]
        
        
        