#TWIST: If there is a tie for the fewest votes, eliminate the candidate who is alphabetically LAST.
#TRACE: Round 1 counts are A=1 B=1 C=1 ; tie -> eliminate C

def solve_c6(ballots, candidates):
 
    active = set(candidates)
 
    while True:
 
        count = {c: 0 for c in active}
 
        for ballot in ballots:

            for choice in ballot:

                if choice in active:

                    count[choice] += 1

                    break
 
        total = len(ballots)

        for c in count:

            if count[c] > total / 2:

                return c

        min_votes = min(count.values())
 
        losers = [c for c in count if count[c] == min_votes]

        eliminate = max(losers)
 
        active.remove(eliminate)
 
 
ballots = [

    ["A","B","C"],

    ["B","A","C"],

    ["C","A","B"]

]
candidates = ["A", "B", "C"]

print("Winner:", solve_c6(ballots, candidates))
 