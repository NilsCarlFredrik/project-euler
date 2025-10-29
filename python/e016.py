# Project Euler Problem 16
# Power Digit Sum
#
# https://projecteuler.net/problem=16
#
# Answer: 1366
#
# Nils Broman, 2025-10-29

import eulertools

@eulertools.timer_decorator
def power_digit_sum(power = 1000):
    number = 2**power
    digit_sum = sum(int(char) for char in str(number))
    return str(digit_sum)

if __name__ == "__main__":
    print("Answer: " + power_digit_sum())