# Project Euler Problem 7
# 10 001st Prime
#
# https://projecteuler.net/problem=7
#
# Answer: 104743
#
# Nils Broman, 2025-10-27

import eulertools, math

@eulertools.timer_decorator
def nth_prime(N=10001):
    n = 1
    i = 1
    while n < N:
        i += 2
        if is_prime(i):
            n += 1
    return str(i)

def is_prime(n):
    if n < 2:
        return False
    elif n == 2: 
        return True
    elif n % 2 == 0:
        return False
    else:
        for i in range(3, math.isqrt(n) + 1, 2):
            if n % i == 0:
                return False
        return True
    
if __name__ == "__main__":
    print("Answer: " + nth_prime())