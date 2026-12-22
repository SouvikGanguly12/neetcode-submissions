class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not s or not t or len(s) < len(t):
            return ""
        need = {}
        for char in t:
            need[char] = need.get(char, 0)+1
        have = {}
        required_unique = len(need)
        formed = 0
        left = 0
        min_len = float('inf')
        min_start = 0
        for right in range(len(s)):
            char = s[right]
            have[char] = have.get(char, 0) + 1
            if char in need and have[char] == need[char]:
                formed += 1
            while formed == required_unique:
                window_len = right - left + 1
                if window_len < min_len:
                    min_len = window_len
                    min_start = left
                left_char = s[left]
                have[left_char] -= 1
                if left_char in need and have[left_char] < need[left_char]:
                    formed -= 1
                left += 1
        return "" if min_len == float("inf") else s[min_start : min_start + min_len]