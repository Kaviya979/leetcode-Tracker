# Last updated: 29/12/2026, 14:59:50
1class Solution:
2    def removeDuplicates(self, nums):
3
4        if len(nums) == 0:
5            return 0
6
7        i = 0
8
9        for j in range(1, len(nums)):
10
11            if nums[i] != nums[j]:
12                i += 1
13                nums[i] = nums[j]
14
15        return i + 1