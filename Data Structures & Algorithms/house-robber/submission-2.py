class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        n = len(nums)
        cache = [-1] * n
        cache[0] = nums[0]
        cache[1] = max(nums[0], nums[1])

        for i in range(2, n):
            cache[i] = max(nums[i] + cache[i - 2], cache[i - 1])
        
        return cache[n - 1]