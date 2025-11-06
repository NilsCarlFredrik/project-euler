# Project Euler Problem 19
# Counting Sundays
#
# https://projecteuler.net/problem=19
#
# Answer: 171
#
# Nils Broman, 2025-11-06

import eulertools
import datetime

@eulertools.timer_decorator
def count_sundays(start_year=1901, end_year=2000):
    sunday_count = sum(1 for year in range(start_year, end_year + 1)
                       for month in range(1, 13)
                       if datetime.date(year, month, 1).weekday() == 6)
    return str(sunday_count)

#TODO: Maybe solve without datetime module, if can be arsed

if __name__ == "__main__":
    print("Answer: " + count_sundays())