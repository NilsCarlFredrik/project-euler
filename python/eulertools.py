# Some reusable tools for the Euler Project problems
#
# Nils Broman, 2025-10-27

import time, math
from functools import wraps, cache



# A decorator that prints the execution time of a function
def timer_decorator(func):
    @wraps(func)
    def inner(*args, **kwargs):
        start_time = time.time()
        retval = func(*args, **kwargs)
        print(f"{func.__name__} executed in {(time.time() - start_time)*1e3:.2f} ms")
        return retval
    return inner


# A Timer class that prints the total execution time of 
class Timer:
    def __enter__(self):
        self._enter_time = time.time()

    def __exit__(self, *exc_args):
        self._exit_time = time.time()
        print(f"{(self._exit_time - self._enter_time)*1e3:.2f} ms elapsed")


# Checks if a number (integer) n is prime
def is_prime(n: int):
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
    

# Returns a list of all primes up to N, using Sieve of Eratosthenes
def list_primes(N: int):
    sieve = [True] * (N+1)
    sieve[0] = False
    sieve[1] = False
    for i in range(2, math.isqrt(N) + 1):
        if sieve[i]:
            for j in range(i*i, N + 1, i):
                sieve[j] = False
    return [i for (i, prime) in enumerate(sieve) if prime]

# Factorial function with caching
@cache
def factorial(n):
    return n * factorial(n-1) if n else 1

# Combinations function n choose k
def combinations(n, k):
    return factorial(n)//(factorial(k)*(factorial(n-k)))
