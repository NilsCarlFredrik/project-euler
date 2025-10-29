# Project Euler Problem 6
# Sum Square Difference
#
# https://projecteuler.net/problem=6
#
# Answer: 25164150
#
# Nils Broman, 2025-10-27

import eulertools

# Bruteforce alternative (fine for smaller values of n)
@eulertools.timer_decorator
def sum_square_diff(n=100):
    s1 = sum(a for a in range(1, n + 1))
    s2 = sum(b**2 for b in range(1, n +1))
    return str(s1**2 - s2)

# Using the formulas for triangular/square puramidal numbers (much faster for larger n)
@eulertools.timer_decorator
def sum_square_diff_v2(n=100):
    s1 = n * (n + 1) // 2 # Triangular number
    s2 = n * (n + 1) * (2*n + 1) // 6 # Square pyramidal number
    return str(s1**2 - s2)



if __name__ == "__main__":
    print("Answer: " + sum_square_diff())
    print("Answer: " + sum_square_diff_v2())