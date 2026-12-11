
class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        without_change = 0
        with_change = 0

        for ch in t:
            old_without = without_change
            old_with = with_change

            # Match without replacement
            if old_without < len(s) and s[old_without] == ch:
                without_change = old_without + 1

            # Match using the replacement
            if old_with < len(s) and s[old_with] == ch:
                with_change = old_with + 1

            # Replace one character with the current character
            if old_without < len(s):
                with_change = max(with_change, old_without + 1)

        return with_change == len(s) or without_change == len(s)
