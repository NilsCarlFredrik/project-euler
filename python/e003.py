# Project Euler Problem 3
# Largest Prime Factor
#
# https://projecteuler.net/problem=3
#
# Answer: 6857
#
# Nils Broman, 2025-10-27

import eulertools, math

@eulertools.timer_decorator
def largest_prime(n = 600851475143):
    p = 2
    while True:
        p = smallest_prime(n, p)
        if p < n:
            n //= p
        else:
            return str(n)


def smallest_prime(n, p=2):
    for i in range(p, math.isqrt(n)+1):
        if n % i == 0:
            return i
    return n

if __name__ == "__main__":
    print("Answer: " + largest_prime())