# Project Euler Problem 2
# Even Fibonacci Numbers
#
# https://projecteuler.net/problem=2
#
# Answer: 4613732
#
# Nils Broman, 2025-10-27

import eulertools

@eulertools.timer_decorator
def sum_even_fib():
    ans = 0
    x, y = 1, 2
    while x <= 4000000:
        if x % 2 == 0:
            ans += x
        x, y = y, x + y
    return str(ans)


if __name__ == "__main__":
    print("Answer: " + sum_even_fib())