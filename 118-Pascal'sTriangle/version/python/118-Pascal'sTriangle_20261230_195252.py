# Last updated: 30/12/2026, 19:52:52
1class Solution:
2    def generate(self, numRows):
3
4        result = []
5
6        for i in range(numRows):
7
8            row = [1] * (i + 1)
9
10            for j in range(1, i):
11
12                row[j] = result[i-1][j-1] + result[i-1][j]
13
14            result.append(row)
15
16        return result