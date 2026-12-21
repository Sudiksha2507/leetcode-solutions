class Solution:
    def toHex(self, num: int) -> str:
        if num == 0:
            return "0"

        hex_chars = "0123456789abcdef"
        res = ""

        num = num & 0xffffffff

        while num > 0:
            rem = num & 15
            res = hex_chars[rem] + res
            num >>= 4

        return res