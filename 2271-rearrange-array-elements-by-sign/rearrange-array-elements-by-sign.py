class Solution(object):
    def rearrangeArray(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        pos=[x for x in nums if x>0]
        neg=[x for x in nums if x<0]
        ans=[]
        for i in range(len(pos)):
            ans.append(pos[i])
            ans.append(neg[i])
        return ans
        