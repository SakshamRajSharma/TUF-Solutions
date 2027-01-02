class Solution:
    def subsetSums(self, nums):
        result = []

        def backtrack(index, current_sum):
            if index == len(nums):
                result.append(current_sum)
                return

            # Include current element
            backtrack(index + 1, current_sum + nums[index])

            # Exclude current element
            backtrack(index + 1, current_sum)

        backtrack(0, 0)

        return result