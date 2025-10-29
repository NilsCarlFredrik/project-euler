# Project Euler Problem 15
# Lattice Paths
#
# https://projecteuler.net/problem=15
#
# Answer: 137846528820
#
# Nils Broman, 2025-10-29

import eulertools, functools

@functools.cache
def factorial(n):
    return n * factorial(n-1) if n else 1

@eulertools.timer_decorator
def combinations(n, k):
    return factorial(n)//(factorial(k)*(factorial(n-k)))

if __name__ == "__main__":
    print("Answer: " + str(combinations(40,20)))