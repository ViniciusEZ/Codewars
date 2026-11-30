def danspower(n: int, p: int) -> int:
    return pow(n, p) if pow(n, p) % 2 == 0 else round(pow(n, p), -1)



print(danspower(6, 9))