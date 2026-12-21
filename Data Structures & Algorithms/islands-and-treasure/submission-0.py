from collections import deque

class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        #add every treasure chest to a queue -> pop from the queue and run bfs, keep a distance increment and every time we hit land -> update that land with the distance increment
        inf = 2147483647
        queue = deque()

        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col] == 0:
                    queue.append((row, col))

        neighbors = [(0, 1), (1, 0), (-1, 0), (0, -1)] #loop through each neighbor in bfs

        while queue:
            currRow, currCol = queue.popleft()

            for dRow, dCol in neighbors:
                newRow = currRow + dRow
                newCol = currCol + dCol

                if newRow >= len(grid) or newCol >= len(grid[0]) or newRow < 0 or newCol < 0 or grid[newRow][newCol] != inf:
                    continue
                grid[newRow][newCol] = grid[currRow][currCol] + 1
                queue.append((newRow, newCol))



        