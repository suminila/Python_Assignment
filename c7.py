# TWIST: Grades are NOT fixed marks and They are based on class average (relative scoring)
# TRACE: Same marks can get different grades depending on group

def grades(scores):

    avg = sum(scores) // len(scores)

    res = []

    for s in scores:

        if s >= avg + 15:
            res.append("A")

        elif s >= avg + 5:
            res.append("B")

        elif s >= avg - 5:
            res.append("C")

        elif s >= avg - 15:
            res.append("D")

        else:
            res.append("F")

    return res


print(grades([50, 55, 60, 62, 63]))