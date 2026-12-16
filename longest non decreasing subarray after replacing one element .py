class Solution:
    def longestSubarray(self, nums: List[int]) -> int:

        n = len(nums)          # Stores the length of the array

        prevlen = 0            # Length of the previous increasing segment

        curr = 1               # Length of the current increasing segment

        result = 1             # Stores the maximum subarray length found

        i = 0                  # Starting index of the current segment

        while i < len(nums):   # Traverse the entire array

            j = i              # Start checking from index i

            # Find the longest non-decreasing segment starting at i
            while (j + 1 < n and nums[j] <= nums[j + 1]):
                j += 1         # Move forward while elements are non-decreasing

            curr = j - i + 1   # Calculate the length of the current segment

            # If we can modify one element, length can increase by 1
            # min(n, curr+1) ensures length never exceeds array size
            result = max(result, min(n, curr + 1))

            # Check whether previous and next segments can be connected
            if i >= 2 and i < n - 1:

                # Check if changing the last element of the previous
                # segment can connect it with the current segment
                changeleft = nums[i - 2] <= nums[i]

                # Check if changing the first element of the current
                # segment can connect it with the previous segment
                changei = nums[i - 1] <= nums[i + 1]

                # If either modification allows connection
                if changeleft or changei:

                    # Combine the lengths of previous and current segments
                    result = max(result, prevlen + curr)

            prevlen = curr       # Store current segment length for next iteration

            i = j + 1             # Move to the beginning of the next segment

        return result             # Return the maximum length found