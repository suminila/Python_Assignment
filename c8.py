#TWIST: If the links form a loop (cycle), there is no starting point, so we return “CYCLE DETECTED” instead of an order.
#TRACE: Start from the item with no predecessor and follow each link step by step until the end to build the full chain.
def solve_c8(pairs):
    next_map = {}
    prev_map = {}

    for a, b in pairs:
        next_map[a] = b
        prev_map[b] = a

    start = None
    for x in next_map:
        if x not in prev_map:
            start = x
            break

    if start is None:
        return "CYCLE DETECTED"

    result = []
    current = start

    while current in next_map:
        result.append(current)
        current = next_map[current]

    result.append(current)

    return result

pairs = [("c", "d"), ("a", "b"), ("b", "c")]

print(solve_c8(pairs))