class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = collections.defaultdict(int)

        for num in nums:
            count[num] += 1

        buckets = [[] for i in range((len(nums) + 1))] 
        for num, freq in count.items():
            buckets[freq].append(num)

        
        res, counter = [], len(buckets) - 1
        for i in range(len(buckets) - 1, 0, -1):
            if k == 0: return res
            for num in buckets[i]:
                if k > 0: res.append(num)
                k -= 1

        return res 