class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        heapq.heapify_max(nums)

        result = []
        while k > 0:
            result.append(heapq.heappop_max(nums))
            k -= 1

        return result[-1]