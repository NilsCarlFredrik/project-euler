# Project Euler Problem 4
# Largest Palindrome Product
#
# https://projecteuler.net/problem=4
#
# Answer: 906609
#
# Nils Broman, 2025-10-27

import eulertools

# Simple but inefficient
@eulertools.timer_decorator
def largest_palindrome_product():
    ans = max(x * y 
              for x in range(100, 1000) 
              for y in range(100, 1000) 
              if str(x*y) == str(x*y)[::-1])
    return str(ans)

# >100x faster
@eulertools.timer_decorator
def largest_palindrome_product_v2():
    best = 0
    for a in range(999, 99, -1):      
        for b in range(a, 99, -1):  # start at a to avoid duplicate pairs
            prod = a * b
            if prod <= best:
                break  # b only gets smaller; no need to continue
            if str(prod) == str(prod)[::-1]:
                best = prod
                break  # b only gets smaller; no need to continue
    return str(best)


if __name__ == "__main__":
    print("Answer: " + largest_palindrome_product())
    print("Answer: " + largest_palindrome_product_v2())