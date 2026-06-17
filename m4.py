# TWIST: When a 0 is encountered, output 0 and reset the running maximum.
# TRACE: In [3, 1, 4, 0, 2, 5, 1], right after the 0, the running max becomes 2 then 5

def solve_m4(nums):
    current_max = 0
    res = []

    for x in nums:
        if x == 0:
            current_max = 0
            res.append(0)
        else:
            current_max = max(current_max, x)
            res.append(current_max)

    return res

nums = [3, 1, 4, 0, 2, 5, 1]
print(solve_m4(nums))