#!/usr/bin/python3
import sys


def factorial(n):
    """Return the factorial of a non-negative integer."""
    if n < 0:
        raise ValueError("factorial is not defined for negative numbers")

    result = 1
    while n > 1:
        result *= n
        n -= 1
    return result


f = factorial(int(sys.argv[1]))
print(f)
