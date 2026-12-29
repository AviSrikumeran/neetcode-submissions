class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
       left = 0
       right = len(nums) - 1

       pairs = [(num, i) for i, num in enumerate(nums)]
       pairs.sort()

       while (left < right):

            currVal = pairs[left][0] + pairs[right][0]

            if (currVal == target):
                return sorted([pairs[left][1], pairs[right][1]])
            elif (currVal > target):
                right -= 1
            else:
                left += 1
            
