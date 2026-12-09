class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        mpp = {}
        for s in strs:
            count = [0] * 26
            for ch in s:
                index = ord(ch) - ord('a')
                count[index] += 1
            
            # We create key and then look for char that have same key  
            key = tuple(count)
            if key not in mpp:
                mpp[key] = []
            
            mpp[key].append(s)
        return list(mpp.values())

           
        