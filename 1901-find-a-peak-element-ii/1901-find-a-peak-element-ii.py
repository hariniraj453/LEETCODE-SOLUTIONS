class Solution:
    def findPeakGrid(self, mat):
        m, n = len(mat), len(mat[0])
        left, right = 0, n - 1

        while left <= right:
            mid = (left + right) // 2
            # mid column la max row
            max_row = max(range(m), key=lambda r: mat[r][mid])

            left_val = mat[max_row][mid-1] if mid > 0 else -1
            right_val = mat[max_row][mid+1] if mid < n-1 else -1
            curr = mat[max_row][mid]

            if curr > left_val and curr > right_val:
                return [max_row, mid]
            elif left_val > curr:
                right = mid - 1
            else:
                left = mid + 1