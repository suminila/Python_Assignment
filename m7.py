# TWIST: First take symmetric difference (only unique to one list), then remove numbers divisible by 5, then sort
# TRACE: Symmetric difference = {1,2,6,10,15}; then remove multiples of 5 (10,15) → final = [1,2,6].

def solve_m7(a, b):
    sym = (set(a) - set(b)) | (set(b) - set(a))
    result = [x for x in sym if x % 5 != 0]
    return sorted(result)

a = [1,2,3,4,5,10]                                                                                                         #USER INPUT a = list(map(int, input("Enter list A: ").split())) b = list(map(int, input("Enter list B: ").split()))
b = [3,4,5,6,15]

print(solve_m7(a, b))










