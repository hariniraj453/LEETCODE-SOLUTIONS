class Solution:
    def merge(self, nums1, m, nums2, n):
        nums1_copy = nums1[:m]  # copy operation

        i = 0  # nums1_copy pointer
        j = 0  # nums2 pointer
        k = 0  # nums1 pointer

        while i < m and j < n:
            if nums1_copy[i] <= nums2[j]:
                nums1[k] = nums1_copy[i]
                i += 1
            else:
                nums1[k] = nums2[j]
                j += 1
            k += 1

        # leftover irundha
        while i < m:
            nums1[k] = nums1_copy[i]
            i += 1
            k += 1

        while j < n:
            nums1[k] = nums2[j]
            j += 1
            k += 1