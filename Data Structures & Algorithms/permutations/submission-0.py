class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        #loop through each num: on each num -> make a new permutation of just that number, then make new permutations by also adding that number in every possilbe index of each existing permutation and appending the resulting new permutation -> time: O(n * n!), space: O(n!)

        res = [[nums[0]]]

        for j in range(1, len(nums)):
            nextRes = []
            for perm in res:
                for i in range(len(perm) + 1):
                    copy = perm.copy()
                    copy.insert(i, nums[j])
                    nextRes.append(copy)
                    
            res = nextRes

        return res



            

