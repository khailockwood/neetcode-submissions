import heapq
class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        #try every path to every node
        #store the existing shortest time to that node, every time we get to that node, check against the stored shortest time, update if less
        #Use Dijkstra's and store total time for each path
        '''Dijkstra's: 
            - adjacency list mapping every node to all it's adjacents
            - loop through all neighbors in adj list each time
                - check currDist + dist to neighbor
                    - if that value < distance stored to get there (or no value in distance array):
                        - update distance array with new distance
            
        '''
        distances = {}
        distances[k] = 0

        adjList = {}
        for pair in times:
            source = pair[0]
            target = pair[1]
            distance = pair[2]
            if source not in adjList:
                adjList[source] = [(target, distance)]
            else:
                adjList[source].append((target, distance))

        minHeap = [(0, k)]
        visited = set()

        while minHeap:
            currDist, currNode = heapq.heappop(minHeap)
            visited.add(currNode)

            if len(visited) == n:
                break

            if currDist > distances.get(currNode, float('inf')):
                continue
            
            for neighbor, weight in adjList.get(currNode, []):
                if currDist + weight < distances.get(neighbor, float('inf')):
                    distances[neighbor] = currDist + weight
                    heapq.heappush(minHeap, (currDist + weight, neighbor))

        if len(visited) != n:
            return -1

        final = 0
        for distance in distances:
            if distances[distance] > final:
                final = distances[distance]

        return final
            







