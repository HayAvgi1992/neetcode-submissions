class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        longest = 0
        exist = set()

        for right in range(left, len(s)):
            while s[right] in exist:
                exist.remove(s[left])
                left += 1

            exist.add(s[right])
            longest = max(longest, right - left + 1)

        return longest