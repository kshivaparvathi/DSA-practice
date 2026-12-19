class Solution(object):
    def nextGreaterElement(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[int]
        """
        for i in range(len(nums1)):
            ind=nums2.index(nums1[i])
            found=False
            for j in range(ind,len(nums2)):
                if nums2[j]>nums1[i]:
                    nums1[i]=nums2[j]
                    found=True
                    break
            if found==False:
                nums1[i]=-1
        return nums1
        