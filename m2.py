# TWIST: Count vowels normally (a, e, i, o, u) BUT 'y' is also a vowel only if it is NOT the first letter of a word
# TRACE: "yummy yellow sky"

def vowelcounter(sentence):

    count = 0

    words = sentence.split()

    for word in words:

        for i in range(len(word)):

            ch = word[i].lower()

            if ch in "aeiou":
                count += 1

            elif ch == "y" and i != 0:
                count += 1

    return count


print(vowelcounter("yummy yellow sky"))