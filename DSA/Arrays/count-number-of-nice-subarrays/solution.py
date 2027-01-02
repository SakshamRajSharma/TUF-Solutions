class Solution:
    def numberOfOddSubarrays(self, nums, k):
        prefix_sum = 0
        count = {0: 1}
        result = 0

        for num in nums:
            prefix_sum += num % 2

            result += count.get(prefix_sum - k, 0)

            count[prefix_sum] = count.get(prefix_sum, 0) + 1

        return result