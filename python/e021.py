# Project Euler Problem 21
# Amicable Numbers
#
# https://projecteuler.net/problem=21
#
# Answer: 31626
#
# Nils Broman, 2025-11-06

import eulertools

def sum_of_proper_divisors(n):
    divisors_sum = 1  # 1 is a proper divisor of all n > 1
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            divisors_sum += i
            if i != n // i:
                divisors_sum += n // i
    return divisors_sum

@eulertools.timer_decorator
def sum_amicable_numbers(limit=10000):
    amicable_sum = 0
    for a in range(2, limit):
        b = sum_of_proper_divisors(a)
        if b != a and b < limit:
            if sum_of_proper_divisors(b) == a:
                amicable_sum += a
    return str(amicable_sum)

if __name__ == "__main__":
    print("Answer: " + sum_amicable_numbers())