class Solution(object):
    def runningSum(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        n=len(nums)
        sum=0
        result=[]

        for i in range(n):
            sum+=nums[i]
            result.append(sum)
        return result    
        