class Solution:
    def findAllRecipes(self, recipes: list[str], ingredients: list[list[str]], supplies: list[str]) -> list[str]:
        supply = set(supplies)
        ans = []
        changed = True

        while changed:
            changed = False
            for r, ing in zip(recipes, ingredients):
                if r in supply:
                    continue
                if all(x in supply for x in ing):
                    supply.add(r)
                    ans.append(r)
                    changed = True
        return ans