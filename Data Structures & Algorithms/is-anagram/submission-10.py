class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        tally = collections.defaultdict(int)

        for char in s:
            tally[ord(char)-ord("a")] += 1 

        for i, char in enumerate(t):
            char = ord(char) -ord('a')
            if char not in tally.keys(): 
                return False
            tally[char] -=1
            if tally[char] == 0: del tally[char]

        return True and len(tally.keys())==0