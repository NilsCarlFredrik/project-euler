# Project Euler Problem 20
# Factorial Digit Sum
#
# https://projecteuler.net/problem=20
#
# Answer: 648
#
# Nils Broman, 2025-11-06

import eulertools

@eulertools.timer_decorator
def factorial_digit_sum(n=100):
    n_factorial = eulertools.factorial(n)
    digit_sum = sum(int(char) for char in str(n_factorial))
    return str(digit_sum)

if __name__ == "__main__":
    print("Answer: " + factorial_digit_sum())
