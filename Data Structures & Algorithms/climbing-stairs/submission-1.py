class Solution:
    def climbStairs(self, n: int) -> int:
        if n <= 2:
            return n
        
        # one = ways to reach step (i - 1)
        # two = ways to reach step (i - 2)
        two, one = 1, 2
        
        for _ in range(3, n + 1):
            curr = one + two
            two = one
            one = curr
            
        return one

        