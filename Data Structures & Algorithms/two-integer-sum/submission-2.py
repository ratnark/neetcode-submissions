class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        print(nums, target)

        snums = nums
        for i in range (len(snums)):
            for j in range (i+1, len(snums)):
                if snums[i] + snums[j] == target:
                    return [i,j]