#!/usr/bin/python3
"""
This module calculates the winner of the prime game
"""


def isWinner(x, nums):
    """
    Checks if Ben or Maria wins the prime game
    """

    if x <= 0:
        return None
    if x == 1:
        return "Maria"
    if x == 2:
        return "Ben"

    i = 0
    primes = []
    for num in nums:
        if num in primes:
            pass
        if isPrime(num):
            i += 1
            primes.append(num)
            if i == x:
                break

    if not primes:
        return None
    if len(primes) % 2 == 0:
        return "Ben"
    return "Maria"


def isPrime(i):
    if i <= 2:
        return True
    if i % 2 == 0:
        return False
    for num in range(3, i//2, 2):
        if i % num == 0:
            return False
    return True
