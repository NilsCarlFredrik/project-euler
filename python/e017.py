# Project Euler Problem 17
# Number Letter Counts
#
# https://projecteuler.net/problem=17
#
# Answer: 21124
#
# Nils Broman, 2025-10-29

import eulertools

ONES = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]
ONETIES = ["ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"]
TENS = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]

# Returns the english string (without spaces) for a any integer < 1000000
def num_to_word(n):
    if 0 <= n < 10:
        return ONES[n]
    elif 10 <= n < 20:
        return ONETIES[n%10]
    elif 20 <= n < 100:
        return TENS[n//10] + (num_to_word(n%10) if n%10 else "")
        # return TENS[n//10] + (ONES_AND_ONETIES[n%10] if n%10 else "")
    elif 100 <= n < 1000:
        return num_to_word(n//100) + "hundred" + ("and" + num_to_word(n%100) if n%100 else "")
    elif 1000 <= n < 1000000:
        return (num_to_word(n//1000)) + "thousand" + ("and" if 0 < n%1000 < 100 else "") + (num_to_word(n%1000) if n%1000 else "")

@eulertools.timer_decorator
def total_letters_in_range(N=1000):
    total_letters = sum(len(num_to_word(n)) for n in range(1, N+1))
    return str(total_letters)

if __name__ == "__main__":
    print("Answer " + total_letters_in_range())