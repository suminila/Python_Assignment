# TWIST: Keep only the LAST occurrence of each value and remove earlier duplicates.
# TRACE: In [1, 2, 3, 2, 1, 4], value 1 last appears at index 4, so the 1 at index 0 is discarded.
 
def solve_m3(items):
    result = []
 
    for i in range(len(items)):
        if items[i] not in items[i + 1:]:
            result.append(items[i])
 
    return result
 
 
items = list(map(int, input("Enter numbers separated by spaces: ").split()))
print(solve_m3(items))
 