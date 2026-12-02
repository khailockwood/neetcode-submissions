class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        #brute force: 0(n^2), two nested for loops and you check every temp against all temps after until we get one greater

        # loop until we get a sequence of increasing order, adding to the stack each time:
        #   - upon stop: pop out element at top of stack, compute difference in indices, push to correct position
        #   - keep popping and doing this process until we get a number >= current number

        results = [0] * len(temperatures)
        stack = []

        for i in range(len(temperatures)):
            while stack and temperatures[i] > temperatures[stack[-1]]: #when we get to a number greater than what is at the top of the stack
                prev = stack.pop() #get index at the top of the stack
                results[prev] = i - prev #that nums index in results is the index of curr greater number - index of that num
                #will keep going back until we get a number >= the greater number we stopped at

            stack.append(i) #once we are done, add that index to the stack
            

        
        return results




