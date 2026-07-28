def containsNearbyDuplicate(nums, k):
    d = dict()
    for i in range(len(nums)):
        if nums[i] in d and abs(i - d[nums[i]]) <= k:
            return True
        d[nums[i]] = i
    return False

test = [1,2,3,4,1]
k = 4
print(test, k ,containsNearbyDuplicate(test,k))