# Some reusable tools for the Euler Project problems
#
# Nils Broman, 2025-10-27

import time
from functools import wraps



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

