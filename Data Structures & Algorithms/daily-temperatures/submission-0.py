class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        #brute force: 0(n^2), two nested for loops and you check every temp against all temps after until we get one greater

        # loop until we get a sequence of increasing order, adding to the stack each time:
        #   - upon stop: pop out element at top of stack, compute difference in indices, push to correct position
        #   - keep popping and doing this process until we get a number >= current number

        results = [0] * len(temperatures)
        stack = []

        for i in range(len(temperatures)):
            while stack and temperatures[i] > temperatures[stack[-1]]:
                prev = stack.pop()
                results[prev] = i - prev

            stack.append(i)
            

        
        return results




