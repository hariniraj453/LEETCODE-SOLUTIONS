class Solution:
    def getAncestors(self, n: int, edges: list[list[int]]) -> list[list[int]]:
        rev = [[] for _ in range(n)]
        for u, v in edges:
            rev[v].append(u)
        
        ans = []
        for i in range(n):
            seen = set()
            stack = rev[i][:]
            while stack:
                u = stack.pop()
                if u in seen:
                    continue
                seen.add(u)
                stack.extend(rev[u])
            ans.append(sorted(seen))
        return ans