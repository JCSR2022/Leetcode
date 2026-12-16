class Solution:
    def longestSubarray(self, nums: List[int]) -> int:


        n = len(nums)

        # Longest non-decreasing segment ending at i
        left = [1] * n

        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                left[i] = left[i - 1] + 1

        # Longest non-decreasing segment starting at i
        right = [1] * n

        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1

        # At most one replacement
        ans = max(max(left), max(right))

        for i in range(n):

            left_len = left[i - 1] if i > 0 else 0
            right_len = right[i + 1] if i < n - 1 else 0

            # Replace nums[i] and connect both sides
            if i > 0 and i < n - 1:
                if nums[i - 1] <= nums[i + 1]:
                    ans = max(ans, left_len + 1 + right_len)

            # Replace nums[i] using only the left side
            ans = max(ans, left_len + 1)

            # Replace nums[i] using only the right side
            ans = max(ans, right_len + 1)

        return min(ans, n)




        # #silding window 3 pointers..


        # i=0
        # j=0
        # k=1
        # ans = 1
        # while k<len(nums):
        #     if nums[k]>=nums[k-1]:
        #         ans = max(ans,k-i+1)
        #         k +=1
        #     elif j == i:
        #         j = k
        #     elif j != i:
        #         i = j







            

        





        return 5



