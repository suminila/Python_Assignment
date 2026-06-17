# TWIST: Keep only the LAST occurrence of each value and remove earlier duplicates.
# TRACE: In [1, 2, 3, 2, 1, 4], value 1 last appears at index 4, so the 1 at index 0 is discarded.

def solve_m3(items):
    seen = set()
    result = []

    for x in reversed(items):
        if x not in seen:
            seen.add(x)
            result.append(x)

    return result[::-1]

print(solve_m3([1, 2, 3, 2, 1, 4]))