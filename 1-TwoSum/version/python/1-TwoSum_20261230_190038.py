# Last updated: 30/12/2026, 19:00:38
1class Solution(object):
2    def twoSum(self, nums, target):
3        """
4        :type nums: List[int]
5        :type target: int
6        :rtype: List[int]
7        """
8        for i in range(len(nums)):
9            for j in range(i + 1,len(nums)):
10               if nums[i] + nums[j] == target:
11                return[i , j]