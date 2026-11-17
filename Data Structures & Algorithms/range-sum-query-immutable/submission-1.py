class NumArray:

    def __init__(self, nums: List[int]):
        self.prefix = []
        total = 0
        for i in range(len(nums)):
            total += nums[i]
            self.prefix.append(total)
        print(self.prefix)


    def sumRange(self, left: int, right: int) -> int:
        right_total = self.prefix[right]
        left_total = self.prefix[left - 1] if left > 0 else 0
        return right_total - left_total
        


# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)