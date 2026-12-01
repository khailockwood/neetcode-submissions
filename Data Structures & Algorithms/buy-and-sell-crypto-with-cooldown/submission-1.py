class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        '''dfs trying each path: start at a buy, go down each possible path from that point:
        dfs with memoization, each time we sell we need to jump a day
        dfs needs index and whether we are buying or selling:
        - if buying, need to move i + 1 and subtract prices[i], if selling, need to move i + 2 and add prices[i]
        - also have option to do nothing (skip) -> (i + 1) and don't add anything
        - try each of these options every time
        - update cache with best of theses options every time


        '''
        cache = {}

        def dfs(i, buying):
            if i >= len(prices):
                return 0

            if (i, buying) in cache:
                return cache[(i, buying)]

            if buying:
                cache[(i, buying)] = max(dfs(i + 1, False) - prices[i], dfs(i + 1, True))
            else:
                cache[(i, buying)] = max(dfs(i + 2, True) + prices[i], dfs(i + 1, False))

            return cache[(i, buying)]
        
        return dfs(0, True)


