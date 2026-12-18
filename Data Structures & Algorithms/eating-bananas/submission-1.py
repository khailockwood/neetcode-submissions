import math

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        #Brute force: loop through each pile, subtracting k from each until that pile = 0, increment until we reach h, starting from 1 try each rate k
        #Binary search rate k, upper bound is max(piles)

        #loop through each pile, calculating size p / k, if remainder add 1, add this to tracker
        #when we finish a pile, increment tracker as well

        def canFinish(k):
            tracker = 0
            for pile in piles:
                time = math.ceil(pile / k)
                tracker += time

                if tracker > h:
                    return False

            return True

        def search():
            #binary search: if canFinish true: try smaller k -> move right down to mid-1
            #if canFinish false: try bigger k -> left up to mid + 1

            left = 1
            right = max(piles)

            while left < right:
                mid = (left + right) // 2
                print(mid)

                if canFinish(mid):
                    right = mid
                else:
                    left = mid + 1
            return left

        return search()