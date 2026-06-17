# TWIST: If a field starts with '=', it is treated as a formula and is replaced by the sum of all integer fields to its right in the CSV list.
# TRACE: the '=' field sums the integers to its right: 10 + 20 + 30 = 60

def solve_c4(line):
    result = []
    word = ""
    inside = False

    for ch in line:
        if ch == '"':
            inside = not inside
 
        elif ch == ',' and not inside:
            result.append(word)
            word = ""
 
        else:
            word += ch
 
    result.append(word)
 
    for i in range(len(result)):
        if result[i].startswith('='):
            total = 0
            for x in result[i+1:]:
                try:
                    total += int(x)
                except:
                    pass
            result[i] = str(total)
 
    return result
 
 
mode = input("Type 1 for user input, 2 for default test: ")
 
if mode == "1":
    line = input("Enter CSV line: ")
 
else:
    line = 'x,=,10,20,foo,30' 
 
print(solve_c4(line))