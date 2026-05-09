class Solution:
    def fractionalKnapsack(self, val, wt, capacity):
        weights = sorted(((v/w, w) for v, w in zip(val, wt)),
                         key=lambda x: (-x[0]))
        profit, i, n = 0, 0, len(wt)
        while i < n and capacity:
            profit += weights[i][0] * min(capacity, weights[i][1])
            capacity = max(0, capacity-weights[i][1])
            i += 1
        return profit


if __name__ == "__main__":
    solution = Solution()
    print(solution.fractionalKnapsack([60, 100, 120], [10, 20, 30], 50))
