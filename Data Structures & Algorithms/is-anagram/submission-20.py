class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        # count_map_s = dict()
        # count_map_t = dict()
        # for i in s:
        #     if i not in t:
        #         return False
        #     if i in count_map_s:
        #         count_map_s[i]+=1
        #     else:
        #         count_map_s[i] = 1
        # for j in t:
        #     if j not in s:
        #         return False
        #     if j in count_map_t:
        #         count_map_t[j]+=1
        #     else:
        #         count_map_t[j] = 1
        
        # for letter in count_map_s:
        #     if count_map_s[letter] != count_map_t[letter]:
        #         return False
        # return True


        count_map = dict()
        for i in range(len(s) -1):
            if s[i] not in t:
                return False
            if t[i] not in s:
                return False

            if s[i] in count_map:
                count_map[s[i]]+=1
            else:
                count_map[s[i]] = 1
            
            if t[i] in count_map:
                count_map[t[i]]-=1
            else:
                count_map[t[i]] = -1

        if s[-1] not in t:
                return False
        if t[-1] not in s:
            return False
            
        if s[-1] in count_map:
            count_map[s[-1]]+=1
        else:
            count_map[s[-1]] = 1
        
        if t[-1] in count_map:
            count_map[t[-1]]-=1
        else:
            count_map[t[-1]] = -1
 
        for val in list(count_map.values()):
            if val != 0:
                return False
        return True

            
        