class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        ans = float('inf')
        total = sum(nums)
        left = 0

        for i in range(n):
            left += nums[i]
            right = total - left
            leftavg = left // (i + 1)

            if i == n - 1:
                rightavg = 0
            else:
                rightavg = right // (n - i - 1)

            diff = abs(leftavg - rightavg)

            if diff < ans:
                res = i
                ans = diff

        return res