class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        ans=[]
        c_dict={}
        for i in range(len(nums2)-1,-1,-1):
            while ans and ans[-1]<=nums2[i]:
                ans.pop()
            if not ans:
                c_dict[nums2[i]]=-1
            else:
                c_dict[nums2[i]]=ans[-1]
            ans.append(nums2[i])
        res=[]
        for j in nums1:
            res.append(c_dict[j])
        return res