class Solution:
    def divide(self, dividend: int, divisor: int) -> int:
        d = abs (dividend)
        div = abs (divisor)
        output = 0 

        while d >=div :
            d = d-div
            output += 1

        if (dividend <= 0 and divisor >= 0) or (divisor <= 0 and dividend >=0 ):
            output = - output 

        return output 
        