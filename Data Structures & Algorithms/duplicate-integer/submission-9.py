class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        tally = set()

        for n in nums:
            if n in tally:
                return True
            tally.add(n)
        
        return False