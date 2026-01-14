# Brute Force
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        nums.sort()
        countArr = []
        i = 0
        res = []
        while i < len(nums):
            cur = nums[i]
            count = 1
            while i + 1 < len(nums) and nums[i + 1] == cur:
                i += 1
                count += 1
            if len(countArr) < k:
                countArr.append((cur,count))
            else:
                countArr.sort(key=lambda x: x[1])
                for item in countArr:
                    if item[1] < count:
                        countArr.remove(item)
                        countArr.append((cur,count))
                        break
            i += 1
        for item in countArr:
            res.append(item[0])
        
        return res

#improved brute force
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        nums.sort()
        countArr = []

        i = 0
        while i < len(nums):
            cur = nums[i]
            count = 1
            while i + 1 < len(nums) and nums[i+1] == cur:
                i += 1
                count += 1
            i += 1
            countArr.append((cur,count))

        countArr.sort(key=lambda x: x[1], reverse=True)
        res = []
        for i in range(k):
            res.append(countArr[i][0])
        return res