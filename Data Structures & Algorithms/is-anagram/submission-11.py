class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        tally = collections.defaultdict(int)

        for char in s:
            tally[char] += 1 

        for i, comp in enumerate(t):
            if comp not in tally: 
                return False
            tally[comp] -=1
            if tally[comp] == 0: del tally[comp]
            
        return len(tally) == 0