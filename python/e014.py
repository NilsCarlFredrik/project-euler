# Project Euler Problem 14
# Longest Collatz Sequence
#
# https://projecteuler.net/problem=14
#
# Answer: 837799
#
# Nils Broman, 2025-10-29

import eulertools, functools

# Recursive computation of collatz lengths
@functools.cache # cashe for faster compute
def collatz_sequence_length(n):
    if n == 1:
        return 1
    if n % 2 == 0:
        return(collatz_sequence_length(n//2) + 1)
    else:
        return(collatz_sequence_length(n*3 + 1) + 1)


@eulertools.timer_decorator
def longest_collatz_sequence_starter(start_limit = 1000000):
    max_start_number = max(range(1, start_limit), key=collatz_sequence_length)
    return str(max_start_number)

if __name__ == "__main__":
    # print("Answer (number, length): " + longest_collatz_sequence())
    print("Answer: " + longest_collatz_sequence_starter())

### OLD / UNUSED ###

# def longest_collatz_sequence(start_limit = 1000000):
#     max_length = 0
#     max_start = 0
#     for i in range(1, start_limit):
#         # max_length = max(collatz_sequence_length(i), max_length)
#         length = collatz_sequence_length(i)
#         if length > max_length:
#             max_length = length
#             max_start = i
#     return str((max_start, max_length))
