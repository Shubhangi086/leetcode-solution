class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        res=[]
        c_dict={}
        for i in range(len(nums2)):
            next_greater = -1
            for k in range(i + 1, len(nums2)):
                if nums2[k] > nums2[i]:
                    next_greater = nums2[k]
                    break
            c_dict[nums2[i]] = next_greater
        for j in nums1:
            res.append(c_dict[j])
        return res