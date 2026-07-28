class Solution(object):
    def twoSum(self, nums, target):
        d = dict()
        for i in range(len(nums)):
            need = target - nums[i]
            if need in d:
                return [d[need], i]
            d[nums[i]] = i
        return []


sol = Solution()
print(sol.twoSum([2, 7, 11, 15], 9))   # expected [0, 1]
print(sol.twoSum([3, 2, 4], 6))        # expected [1, 2]
print(sol.twoSum([3, 3], 6))           # expected [0, 1]