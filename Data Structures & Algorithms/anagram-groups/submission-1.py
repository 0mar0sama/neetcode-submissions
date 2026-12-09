from typing import List

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashMap = {}
        for s in strs:
            # Sort the string to use as a key
            sorted_str = ''.join(sorted(s))
            if sorted_str in hashMap:
                hashMap[sorted_str].append(s)
            else:
                hashMap[sorted_str] = [s]
        return list(hashMap.values())