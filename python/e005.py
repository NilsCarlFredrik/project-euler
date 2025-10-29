# Project Euler Problem 5
# Smallest Multiple
#
# https://projecteuler.net/problem=5
#
# Answer: 232792560
#
# Nils Broman, 2025-10-27

import eulertools, math

# Using math.lcm
@eulertools.timer_decorator
def smallest_multiple(n = 20):
    ans = math.lcm(*range(1, n + 1))
    return str(ans)



# Custom iterative alternative
@eulertools.timer_decorator
def smallest_multiple_v2(n = 20):
    result = 1
    for i in range(1, n + 1):
        result = lcm(result, i)
    return str(result)

# Euclidean gcd algorithm
def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

def lcm(a, b):
    return (a * b) // gcd(a, b)


# TODO: Maybe also try using prime factorization, though it's prob slower (and far less elegant)


if __name__ == "__main__":
    print("Answer: " + smallest_multiple())
    print("Answer: " + smallest_multiple_v2())