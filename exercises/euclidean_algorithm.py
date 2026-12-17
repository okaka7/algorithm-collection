def solve(a: int, b: int) -> int:
    """整数 a と b の最大公約数を返す。両方が 0 なら 0。"""
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a
