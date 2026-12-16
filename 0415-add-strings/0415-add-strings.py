class Solution:
    def addStrings(self, num1: str, num2: str) -> str:
        def helper(i: int, j: int, carry: int, res: list[str]) -> None:
            if i < 0 and j < 0 and carry == 0:
                return

            d1 = ord(num1[i]) - ord("0") if i >= 0 else 0
            d2 = ord(num2[j]) - ord("0") if j >= 0 else 0

            total = d1 + d2 + carry
            res.append(str(total % 10))
            helper(i - 1, j - 1, total // 10, res)

        res: list[str] = []
        helper(len(num1) - 1, len(num2) - 1, 0, res)
        return "".join(reversed(res))
