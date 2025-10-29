# Project Euler Problem 12
# Highly Divisible Triangular Number
#
# https://projecteuler.net/problem=12
#
# Answer: 76576500
#
# Nils Broman, 2025-10-29

import eulertools, math, itertools


# Returns the number of divisors for the number N
def count_divisors(N):
    count = 0
    isqrt_N = math.isqrt(N)

    for n in range(1, isqrt_N + 1):
        if N % n == 0:
            count += 2
    if isqrt_N**2 == N:
        count -= 1

    return count
# TODO: Maybe also try counting divisors using primes? 

# Uses the formula for triangular numbers: [T_n = n(n+1)/2], and count divisors of the two factors seperately for faster compute
@eulertools.timer_decorator
def smallest_triangle_with_n_divisors(divisor_threshold = 500):
    for n in itertools.count(1):
        if n % 2 == 0:
            a, b = n // 2, n + 1
        else:
            a, b = n, (n + 1) // 2
        if count_divisors(a) * count_divisors(b) > divisor_threshold:
            return str(a*b)


if __name__ == "__main__":
    print("Answer: " + smallest_triangle_with_n_divisors())


### OLD / UNUSED ###
 
# # Returns a list of all divisors for N
# @eulertools.timer_decorator
# def get_divisors(N):
#     small_divisors = []
#     large_divisors = []
#     isqrt_N = math.isqrt(N)

#     for n in range(1, isqrt_N + 1):
#         if N % n == 0:
#             small_divisors.append(n)
#             large_divisors.append(N//n)
#     if isqrt_N**2 == N:
#         small_divisors.pop()

#     return small_divisors + large_divisors[::-1]

# # Returns the number of divisors for N
# def count_divisor(N):
#     return len(get_divisors(N))

### v1 brute force
# @eulertools.timer_decorator
# def smallest_triangle_with_n_divisors(divisor_threshold = 500):
#     triangle = 0

#     for i in itertools.count(1):
#         triangle += i
#         if count_divisors(triangle) > divisor_threshold:
#             return str(triangle)