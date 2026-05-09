import heapq


class Solution:
    def jobSequencing(self, deadline, profit):
        events = sorted(zip(deadline, profit), key=lambda x: (x[0]))
        heap = []
        for d, p in events:
            heapq.heappush(heap, p)
            if len(heap) > d:
                heapq.heappop(heap)
        return [len(heap), sum(heap)]


if __name__ == "__main__":
    solution = Solution()
    print(solution.jobSequencing([4, 1, 1, 1], [20, 10, 40, 30]))
