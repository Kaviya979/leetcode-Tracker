# Last updated: 31/12/2026, 14:48:56
1class Solution:
2    def reverseString(self, s):
3        left = 0
4        right = len(s) - 1
5
6        while left < right:
7            s[left], s[right] = s[right], s[left]
8
9            left += 1
10            right -= 1