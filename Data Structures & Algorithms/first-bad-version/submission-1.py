# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        left, right = 1, n

        version = 0
        while left < right:
            version = (left + right) // 2

            res = isBadVersion(version)
            # 1 2 3 4 5 6, bad = 4
            # version/mid = 3

            if res == True:
                right = version
            else:
                left = version + 1

        return left
        
