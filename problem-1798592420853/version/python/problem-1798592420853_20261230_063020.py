# Last updated: 30/12/2026, 06:30:20
1class Solution:
2    def maxProfit(self, prices):
3
4        min_price = float('inf')
5        max_profit = 0
6
7        for price in prices:
8
9            if price < min_price:
10                min_price = price
11
12            profit = price - min_price
13
14            if profit > max_profit:
15                max_profit = profit
16
17        return max_profit