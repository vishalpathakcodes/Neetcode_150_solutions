class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        mp=collections.defaultdict(int)
        i,j,n=0,0,len(s)
        ans=0
        while(j<n):
            mp[s[j]]+=1
            while(i<j and mp[s[j]]>=2):
                mp[s[i]]-=1
                i+=1
            ans=max(ans,j-i+1)
            j+=1
        return ans
            
