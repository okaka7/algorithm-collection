def solve(values: list[int], target: int) -> int:
    """target が最初に現れる添字を返す。見つからなければ -1。"""
    for index, value in enumerate(values):
        if value == target:
            return index
    return -1
