class Solution:
    def longestConsecutive(self, num: List[int]) -> int:
        s = set(num)
        long = 0
        for n in s:
            if (n-1) not in s:
                l = 1
                while (n+l) in s:
                    l += 1
                long =max(long,l)
        return long

        