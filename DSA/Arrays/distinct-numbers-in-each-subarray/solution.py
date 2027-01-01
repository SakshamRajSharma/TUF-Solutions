class Solution:
    def distinctNumbers(self, nums, k):
        from collections import defaultdict

        freq = defaultdict(int)
        ans = []

        # Create the first window
        for i in range(k):
            freq[nums[i]] += 1

        ans.append(len(freq))

        # Slide the window
        for i in range(k, len(nums)):
            # Remove the outgoing element
            outgoing = nums[i - k]
            freq[outgoing] -= 1

            if freq[outgoing] == 0:
                del freq[outgoing]

            # Add the incoming element
            freq[nums[i]] += 1

            # Count distinct elements
            ans.append(len(freq))

        return ans