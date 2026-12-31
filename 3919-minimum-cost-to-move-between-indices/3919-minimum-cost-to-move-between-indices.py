class Solution:
    def minCost(self, nums: list[int], queries: list[list[int]]) -> list[int]:
        n=len(nums)
        closest=[0]*n
        closest[0]=1
        closest[n-1]=n-2
        for i in range(1,n-1):
            left_dist=nums[i]-nums[i-1]
            right_dist=nums[i+1]-nums[i]
            if left_dist<=right_dist:
                closest[i]=i-1
            else:
                closest[i]=i+1

        pre_cost=[0]*n
        for i in range(1,n):
            step=1 if closest[i-1]==i else (nums[i]-nums[i-1])
            pre_cost[i]=pre_cost[i-1]+step
        
        suf_cost=[0]*n
        for i in range(n-2,-1,-1):
            step=1 if closest[i+1]==i else (nums[i+1]-nums[i])
            suf_cost[i]=suf_cost[i+1]+step

        ans=[]
        for li,ri in queries:
            if li<ri:
                ans.append(pre_cost[ri]-pre_cost[li])
            else:
                ans.append(suf_cost[ri]-suf_cost[li])
        return ans

