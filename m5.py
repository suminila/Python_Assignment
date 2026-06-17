# TWIST: Count words without considering uppercase/lowercase, but return the winner in the casing it first appeared.
# TRACE: In "Go go STOP Stop go Stop", go=3 and stop=3. Counts tie, so "go" wins because it is shorter. Return "Go".

def solve_m5(sentence):
    words = sentence.split()

    count = {}
    first = {}

    for word in words:
        w = word.lower()

        if w not in count:
            count[w] = 1
            first[w] = word
        else:
            count[w] += 1

    winner = None

    for w in count:
        if winner is None:
            winner = w

        elif count[w] > count[winner]:
            winner = w

        elif count[w] == count[winner]:
            if len(first[w]) < len(first[winner]):
                winner = w
            elif len(first[w]) == len(first[winner]) and w < winner:
                winner = w

    return first[winner]

sentence = input("Enter a sentence: ")
print(solve_m5(sentence))