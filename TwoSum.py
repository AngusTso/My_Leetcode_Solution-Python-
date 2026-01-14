class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i in range(len(nums)):
            minusTarget = target - nums[i]
            for j in range(i + 1, len(nums)):
                if nums[j] == minusTarget:
                    return [i,j]

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        numDict = dict()
        for i in range(len(nums)):
            if target - nums[i] not in numDict:
                numDict[nums[i]] = i
            else:
                return [i,numDict[target - nums[i]]]