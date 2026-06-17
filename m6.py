# TWIST: Don’t use sqrt, only use x² + y² to decide inside / boundary / outside and scoring: +1 (inside), -1 (boundary), 0 (outside)
# TRACE: For each point compute d2 = x² + y² and compare with r²

def solve_m6(points, r):
    r2 = r * r
    score = 0

    for x, y in points:
        d2 = x * x + y * y

        if d2 < r2:
            score += 1
        elif d2 == r2:
            score -= 1

    return score

points = [(0,0),(3,0),(5,0),(0,5),(4,3)]
r = 5

print(solve_m6(points, r))





