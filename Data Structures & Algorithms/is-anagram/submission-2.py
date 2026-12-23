from collections import Counter
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # need to check if the strings are the same length
        if len(s) != len(t):
            return False
        # count each character in s
        count = Counter(s)
        # decrement from t and check if the counts are negative
        for char in t:
            count[char] -= 1
            if count[char] < 0:
                return False
        return True