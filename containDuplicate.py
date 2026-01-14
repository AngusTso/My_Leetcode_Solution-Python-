class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        sortedList = sorted(nums)
        for i in range(len(sortedList) - 1):
            if sortedList[i] == sortedList[i + 1]:
                return True
        return False
    
class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
       numsSet = set(nums)
       return not len(nums) == len(numsSet)
        