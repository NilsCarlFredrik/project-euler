# Project Euler Problem 1
# Multiples of 3 or 5
#
# https://projecteuler.net/problem=1
#
# Answer: 233168
#
# Nils Broman, 2025-10-27

import eulertools

@eulertools.timer_decorator
def sum_multiples_3_or_5():
    ans = sum(n for n in range(1000) if (n % 3 == 0 or n % 5 == 0))
    return str(ans)

if __name__ == "__main__":
    print("Answer: " + sum_multiples_3_or_5())