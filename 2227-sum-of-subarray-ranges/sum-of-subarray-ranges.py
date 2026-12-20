class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:

        size = len(nums)
        ans = 0

        for i in range(size):
            curr_min = nums[i]
            curr_max = nums[i]
            for j in range(i,size):
                curr_min = min(curr_min,nums[j])
                curr_max = max(curr_max,nums[j])
                ans += abs(curr_max-curr_min)

        return ans
        