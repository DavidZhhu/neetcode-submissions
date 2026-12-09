class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dic = {}
        j = 0
        for i in nums:
            if -i in dic:
                return [dic[-i], j]
            else:
                dic[i-target] = j
                j += 1
