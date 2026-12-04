class Solution:
    def circularArrayLoop(self, nums: list[int]) -> bool:
        n = len(nums)

        def nxt(i):
            return (i + nums[i]) % n

        for i in range(n):

            slow = fast = i
            direction = nums[i] > 0

            while True:

                if (nums[slow] > 0) != direction:
                    break

                if (nums[fast] > 0) != direction:
                    break

                if (nums[nxt(fast)] > 0) != direction:
                    break

                slow = nxt(slow)
                fast = nxt(nxt(fast))

                if slow == fast:

                    if slow == nxt(slow):
                        break

                    return True

        return False