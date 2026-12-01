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
    sieve = sieveOfEratosthenes(max(nums))

    for num in nums:
        primes = 0
        for i in range(num + 1):
            if sieve[i]:
                primes += 1
        if primes % 2 == 0:
            ben += 1
        else:
            maria += 1

    if maria == ben:
        return None
    if maria > ben:
        return "Maria"
    return "Ben"


def sieveOfEratosthenes(n):
    is_prime = [True] * (n + 1)
    is_prime[0] = False
    is_prime[1] = False

    p = 2
    while p * p <= n:
        if is_prime[p]:
            for multiple in range(p * p, n + 1, p):
                is_prime[multiple] = False
        p += 1

    return is_prime
