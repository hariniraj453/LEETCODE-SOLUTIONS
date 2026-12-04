class Solution:
    def strongPasswordChecker(self, s: str) -> int:
        n = len(s)
        has_lower = any(c.islower() for c in s)
        has_upper = any(c.isupper() for c in s)
        has_digit = any(c.isdigit() for c in s)
        missing = 3 - (has_lower + has_upper + has_digit)

        # 3+ same char repeats-a kandupidi
        repeats = []
        i = 0
        while i < n:
            j = i
            while j < n and s[j] == s[i]:
                j += 1
            if j - i >= 3:
                repeats.append(j - i)
            i = j

        # Case 1: Too short
        if n < 6:
            return max(6 - n, missing)

        # Case 2: Length ok (6-20)
        if n <= 20:
            replace = sum(length // 3 for length in repeats)
            return max(replace, missing)

        # Case 3: Too long (>20) - delete pannanum
        delete = n - 20
        # mod 3 order la delete panna replace kuraiyum
        # 1 delete = 1 replace save for len % 3 == 0
        for mod in range(3):
            for idx in range(len(repeats)):
                if delete == 0:
                    break
                if repeats[idx] >= 3 and repeats[idx] % 3 == mod:
                    take = min(delete, mod + 1)
                    repeats[idx] -= take
                    delete -= take
            if delete == 0:
                break

        # Innum delete irundha, 3 delete = 1 replace save
        replace = sum(length // 3 for length in repeats)
        replace = max(replace - delete // 3, 0)

        return (n - 20) + max(replace, missing)