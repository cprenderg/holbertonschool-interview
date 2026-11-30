#!/usr/bin/python3
"""
This module calculates the winner of the prime game
"""


def isWinner(x, nums):
    """
    Checks if Ben or Maria wins the prime game
    """

    if x == 1:
        return "Maria"
    if x == 2:
        return "Ben"

    i = 0
    while i <= x:
        for num in nums:
            if isPrime(num):
                i += 1

    if i % 2 == 0:
        return "Ben"
    return "Maria"


def isPrime(i):
    if i <= 2:
        return True
    for num in range(3, i//2, 2):
        if i % num == 0:
            return False
    return True
