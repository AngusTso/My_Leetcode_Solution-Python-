# brute force
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = []
        for i in range(len(nums)):
            product = 1
            for j in range(len(nums)):
                if i == j:
                    continue
                product *= nums[j]
            res.append(product)
        return res

#prefix and suffix but the suffix using insert is slow as shifting take o(n) each time
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = []
        prefix = [nums[0]]
        suffix = [nums[-1]]
        for i in range(1,len(nums)):
            newVal = nums[i] * prefix[i-1] 
            prefix.append(newVal)
        for i in range(-2,-(len(nums)+1),-1):
            newVal = nums[i] * suffix[i+1] 
            suffix.insert(0,newVal)

        for i in range(len(nums)):
            if i == 0:
                res.append(suffix[i+1])
                continue
            if i == len(nums) -1:
                res.append(prefix[i-1])
                break
            res.append(suffix[i+1] * prefix[i-1])
        return res
# using brute force in the res array append procedure
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = []
        prefix = [nums[0]]
        suffix = [nums[-1]]
        for i in range(1,len(nums)):
            newVal = nums[i] * prefix[i-1] 
            prefix.append(newVal)
        for j in range(-2,-(len(nums)+1),-1):
            newVal = nums[j] * suffix[(j * -1) - 2] 
            suffix.append(newVal)

        for i in range(len(nums)):
            if i == 0:
                res.append(suffix[-2])
                continue
            if i == len(nums) -1:
                res.append(prefix[i-1])
                break
            res.append(suffix[(i * -1 )-2] * prefix[i-1])
        return res
    
# Best solution without using division (more logical than the 3rd one)
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = []
        prefix = [nums[0]]
        suffix = [nums[-1]]
        for i in range(1,len(nums)):
            newVal = nums[i] * prefix[i-1] 
            prefix.append(newVal)
        for j in range(-2,-(len(nums)+1),-1):
            newVal = nums[j] * suffix[(j * -1) - 2] 
            suffix.append(newVal)
        suffix.reverse()
        for i in range(len(nums)):
            if i == 0:
                res.append(suffix[i+1])
                continue
            if i == len(nums) -1:
                res.append(prefix[i-1])
                break
            res.append(suffix[i+1] * prefix[i-1])
        return res