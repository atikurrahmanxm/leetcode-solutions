
class Solution:
    def arrayChange(self, nums: List[int], operations: List[List[int]]) -> List[int]:
        position = {}

        for i in range(len(nums)):
            position[nums[i]] = i

        for old, new in operations:
            index = position[old]

            nums[index] = new

            position[new] = index
            del position[old]

        return nums
