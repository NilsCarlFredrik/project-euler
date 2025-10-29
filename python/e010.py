# Project Euler Problem 10
# Summation of Primes
#
# https://projecteuler.net/problem=10
#
# Answer: 142913828922
#
# Nils Broman, 2025-10-29

import eulertools, math


@eulertools.timer_decorator
def sum_primes(N):
    prime_sum = sum(list_primes(N))
    return str(prime_sum)

# Returns a boolean list for primes up to N, using the Sieve of Eratosthenes (https://en.wikipedia.org/wiki/Sieve_of_Eratosthenes)
def sieve_of_eratosthenes(N):
    is_prime = [True] * (N+1)
    is_prime[0] = False
    is_prime[1] = False
    for i in range(2, math.isqrt(N) + 1):
        if is_prime[i]:
            for j in range(i*i, N + 1, i):
                is_prime[j] = False
    return is_prime

# Returns a list of all primes up to N, using Sieve of Eratosthenes (~20x faster than bf for N = 2000000)
def list_primes(N):
    return [i for (i, is_prime) in enumerate(sieve_of_eratosthenes(N)) if is_prime]


if __name__ == "__main__":
    print("Answer: " + sum_primes(2000000))

### OLD ###
# # Returns a list of all primes up to N by brute force (very slow)
# @eulertools.timer_decorator
# def list_primes_bf(N):
#     primes = []
#     for i in range(N+1):
#         if eulertools.is_prime(i):
#             primes.append(i)
#     return primes