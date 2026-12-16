class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        mp=collections.defaultdict(list)
        for str in strs:
            freq=[0]*26
            for i in range(len(str)):
                freq[ord(str[i])-ord('a')]+=1
            mp[tuple(freq)].append(str)
        ans=[]
        for item in mp:
            ans.append(mp[item])
        return ans