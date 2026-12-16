class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        mp=collections.defaultdict(int)
        res=0
        i,j,maxFreq=0,0,0
        while(j<len(s)):
            mp[s[j]]+=1
            maxFreq=max(maxFreq,mp[s[j]])
            while(j-i+1-maxFreq>k):
                mp[s[i]]-=1
                i+=1
            res=max(res,j-i+1)
            j+=1
        return res