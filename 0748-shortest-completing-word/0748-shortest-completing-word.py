from collections import Counter

class Solution:
    def shortestCompletingWord(self, licensePlate: str, words: list[str]) -> str:
        required = Counter(c.lower() for c in licensePlate if c.isalpha())

        result = ""

        for word in words:
            count = Counter(word.lower())

            if all(count[c] >= required[c] for c in required):
                if not result or len(word) < len(result):
                    result = word

        return result