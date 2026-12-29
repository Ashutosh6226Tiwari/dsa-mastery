class Solution:
    def divide(self, dividend: int, divisor: int) -> int:
        d = abs (dividend)
        div = abs (divisor)
        output = 0 
        negative = (dividend < 0 and divisor >= 0) or (divisor < 0 and dividend >=0 )

        while d >=div :
            counter = 1
            dec = div 

            while d >= dec :
                d -= dec

                output += counter
                counter += counter
                dec += dec
        
        output = output if not negative else - output 

        return min(max (-2**31 , output ) , 2**31-1)


# time complexity = O(log² n)
# space complexity = O(1)
        