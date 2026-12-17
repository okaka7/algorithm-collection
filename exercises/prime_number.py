from math import isqrt


def solve(n: int) -> bool:
    """整数 n が素数なら True を返す。2 未満なら False。"""
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2

    for divisor in range(3, isqrt(n) + 1, 2):
        if n % divisor == 0:
            return False
    return True
