class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        countMap = {}
        result = 0
        L = 0
        maxF = 0

        for R in range(len(s)):
            countMap[s[R]] = 1 + countMap.get(s[R], 0)
            maxF = max(maxF, countMap[s[R]])

            while (R - L + 1) - maxF > k:
                countMap[s[L]] -= 1
                L += 1

            result = max(result, R - L + 1)

        return result