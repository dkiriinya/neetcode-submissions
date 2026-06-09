class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        count = 0
        max_count = 0
        for i in range(0,len(nums)):
            if nums[i] == 1:
                count += 1
            if max_count < count:
                    max_count = count
            if nums[i] == 0:
                count = 0
            print(f"count after index {i}: count: {count}")
        return max_count