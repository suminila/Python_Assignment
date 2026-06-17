# TWIST: < and > only count, not stack rules
# TRACE: (<)> -> () valid, < = 1, > = 1

def bracket_check(s):

    box = []
    left = 0
    right = 0

    for ch in s:

        if ch in "([{":
            box.append(ch)

        elif ch == ")":
            if len(box) == 0 or box[-1] != "(":
                return False
            box.pop()

        elif ch == "]":
            if len(box) == 0 or box[-1] != "[":
                return False
            box.pop()

        elif ch == "}":
            if len(box) == 0 or box[-1] != "{":
                return False
            box.pop()

        elif ch == "<":
            left += 1

        elif ch == ">":
            right += 1

    return len(box) == 0 and left == right


print(bracket_check("([]){}"))
print(bracket_check("(<)>"))
print(bracket_check("([)]"))