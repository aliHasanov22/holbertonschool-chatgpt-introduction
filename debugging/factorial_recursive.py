#!/usr/bin/python3
import sys


def factorial(n):
    """Calculate the factorial of a non-negative integer.

    Function description:
        Recursively multiply n by the factorial of the preceding integer.

    Parameters:
        n (int): The non-negative integer whose factorial is calculated.

    Returns:
        int: The factorial of n.
    """
    if n < 0:
        raise ValueError("factorial is not defined for negative numbers")
    if n == 0:
        return 1
    return n * factorial(n - 1)


f = factorial(int(sys.argv[1]))
print(f)
