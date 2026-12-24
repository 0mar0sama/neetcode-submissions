class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hashSet = set(nums)
        longest = 0

        for n in nums:
            #chech if its the start of a sequence
            if (n-1) not in hashSet:
                length = 0
                while (n + length) in hashSet:
                    length += 1
                longenst = max(length, longest)
            return longest