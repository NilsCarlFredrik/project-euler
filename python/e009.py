# Project Euler Problem 9
# Special Pythagorean Triplet
#
# https://projecteuler.net/problem=9
#
# Answer: 31875000
#
# Nils Broman, 2025-10-29

import eulertools

@eulertools.timer_decorator
def pythagorean_triplet(digit_sum = 1000):
    for a in range(1, digit_sum):
        for b in range(a + 1, digit_sum - a):
            c = digit_sum - a - b
            if a*a + b*b == c*c:
                return str(a*b*c)

if __name__ == "__main__":
    print("Answer: " + pythagorean_triplet())