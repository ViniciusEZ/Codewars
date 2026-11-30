def is_prime(n):
    m = 0
    for i in range(1, n):
        if n % i == 0:
            m += 1
    return m == 1

def primes(start: int, end: int) -> list[int] | None:
    m = 0
    primes = []
    for i in range(start, end+1):
        if (is_prime(i)):
            primes.append(i)
    return primes if primes else None


print(primes(100,  110))