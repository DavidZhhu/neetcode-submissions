class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        s = set()
        j = 0
        for i in nums:
            if -i in s:
                return [nums.index(-i+target), j]
            else:
                s.add(i-target)
                j += 1
