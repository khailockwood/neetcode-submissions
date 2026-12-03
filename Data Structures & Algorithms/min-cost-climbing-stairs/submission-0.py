class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        #choice at each step: step to i + 1 or i + 2
        # try the cost of stepping i + 1 and also the cost of stepping i + 2
        #start at i = 2, update cost based on min(i-1, i-2)

        i = 2
        while i < len(cost):
            cost[i] += min(cost[i-1], cost[i-2])
            i += 1

        return min(cost[len(cost) - 1], cost[len(cost) - 2])
        