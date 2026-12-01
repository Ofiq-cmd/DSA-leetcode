class Solution:
    def minimumPairRemoval(self, nums: List[int]) -> int:
        arr = nums[:]
        ans = 0

        def is_sorted(a):
            for i in range(1, len(a)):
                if a[i] < a[i - 1]:
                    return False
            return True

        while not is_sorted(arr):
            idx = 0
            mn_sum = arr[0] + arr[1]

            for i in range(1, len(arr) - 1):
                s = arr[i] + arr[i + 1]
                if s < mn_sum:
                    mn_sum = s
                    idx = i

            arr[idx] = mn_sum
            arr.pop(idx + 1)
            ans += 1

        return ans