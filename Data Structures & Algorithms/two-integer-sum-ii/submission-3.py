class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:

        left = 0
        right = len(numbers) - 1

        while(left < right):
            currVal = numbers[left] + numbers[right]

            if (currVal == target):
                return sorted([left + 1,right + 1])
            elif (currVal > target):
                right -= 1
            else:
                left += 1
            