// Last updated: 28/12/2026, 15:42:14
1class Solution {
2    public int maxProduct(int[] nums) {
3        int max1 = 0;
4        int max2 = 0;
5        for(int i = 0; i < nums.length; i++){
6            if(nums[i] > max1){
7                max2 = max1;
8                max1 = nums[i];
9            }
10                else if (nums[i] > max2){
11                    max2 = nums[i];
12                }
13           }
14                return (max1 - 1)*(max2 - 1);
15
16            }    
17
18        }
19            
20    
21