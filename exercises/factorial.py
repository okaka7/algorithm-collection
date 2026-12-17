def solve(n: int) -> int:
    """n の階乗を返す。n が 0 なら 1、負なら ValueError。"""
    if n < 0:
        raise ValueError("n は 0 以上の整数である必要があります")

    result = 1
    for factor in range(2, n + 1):
        result *= factor
    return result
