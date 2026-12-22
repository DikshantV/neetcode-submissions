class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        countMap = {}

        for i in range(len(nums)):
            if nums[i] not in countMap:
                countMap[nums[i]] = 1 + countMap.get(nums[i], 0)
            else:
                return nums[i]