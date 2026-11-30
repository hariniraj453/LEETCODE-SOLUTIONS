class Solution:
    def canPartition(self, nums: list[int]) -> bool:
        total = sum(nums)
        if total % 2 != 0: return False
        target = total // 2

        dp = set([0])
        for n in nums:
            new = set()
            for x in dp:
                new.add(x + n)
            dp |= new
            if target in dp: return True
        return target in dp