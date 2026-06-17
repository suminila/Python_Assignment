# TWIST: If a number contains digit '7' anywhere, it becomes "Lucky"
# TRACE: This rule has highest priority (even before Fizz / Buzz / BuzzFizz)

def lucky_fizzbuzz(n):

    result = []

    for i in range(1, n + 1):

        s = str(i)

        if '7' in s:
            result.append("Lucky")

        elif i % 15 == 0:
            result.append("BuzzFizz")

        elif i % 3 == 0:
            result.append("Fizz")

        elif i % 5 == 0:
            result.append("Buzz")

        else:
            result.append(s)

    return result


n = int(input("Enter a number: "))
print(lucky_fizzbuzz(n))