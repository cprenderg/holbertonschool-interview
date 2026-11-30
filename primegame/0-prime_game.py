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

    maria = 0
    ben = 0

    for num in nums:
        if roundWinner(num) == "Maria":
            maria += 1
        if roundWinner(num) == "Ben":
            ben += 1

    if maria == ben:
        return None
    if maria > ben:
        return "Maria"
    return "Ben"


def roundWinner(num):
    primes = 0
    for i in range(num + 1):
        if isPrime(i):
            primes += 1

    if not primes:
        return None
    if primes % 2 == 0:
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
