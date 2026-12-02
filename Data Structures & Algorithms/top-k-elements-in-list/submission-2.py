class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = collections.defaultdict(int)

        for num in nums:
            count[num] += 1

        maxHeap = []
        for num, freq in count.items():
            heapq.heappush(maxHeap, (-freq, num))

        res = []
        while k:
            _, num = heapq.heappop(maxHeap)
            res.append(num)
            k -= 1

        return res 