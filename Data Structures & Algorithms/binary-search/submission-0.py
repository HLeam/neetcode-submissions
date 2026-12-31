class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1

        while l <= r:
            ptr = (l + r) // 2

            if nums[ptr] == target:
                return ptr
            elif nums[ptr] > target:
                r = ptr - 1
            else:
                l = ptr + 1
            
        return -1