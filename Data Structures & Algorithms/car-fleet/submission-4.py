class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        #brute force: create hashmap mapping car to speed,
        #sort position decreasing, loop through position, calculate (target - position) / speed -> if any element takes <= time to reach target then car ahead, it merges
        speeds = {}
        for i in range(len(position)):
            speeds[position[i]] = speed[i]

        posDecr = sorted(position, reverse=True)

        #loop through posDecr, keep a stack of times to reach target 
        # compute time, add it to stack, if stack[-1] <= stack[-2] -> current car caught up -> stack.pop(), len(stack) at end is number of fleets
        stack = []

        for j in range(len(posDecr)):
            time = (target - posDecr[j]) / speeds[posDecr[j]]
            stack.append(time)
            if len(stack) >= 2 and stack[-1] <= stack[-2]: #if a car after another car takes less than or equal time to get to target -> they merge -> one less fleet
                stack.pop()

        return len(stack)


