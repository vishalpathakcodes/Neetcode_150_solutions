class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        q=collections.deque()
        i,j=0,0
        ans=[]
        while(j<len(nums)):
            while(q and nums[j]>q[-1]):
                q.pop()
            q.append(nums[j])
            while(j-i+1>k):
                if(q and nums[i]==q[0]):
                    q.popleft()
                i+=1
            if(j-i+1==k):
                ans.append(q[0])
            j+=1
        return ans