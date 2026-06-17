#TWIST: A team is eliminated after 2 consecutive losses, and after elimination, it is completely ignored in future matches.
#TRACE: A loses match 1 (streak = 1) then match 2 (streak = 2) → A is eliminated

def solve_c3(teams, results):
    loss_streak = {team: 0 for team in teams}
    eliminated = set()

    for teamA, teamB, winner in results:

        # skip match if any team is eliminated
        if teamA in eliminated or teamB in eliminated:
            continue

        loser = teamB if winner == teamA else teamA

        # update streaks
        loss_streak[winner] = 0
        loss_streak[loser] += 1

        # eliminate if 2 consecutive losses
        if loss_streak[loser] == 2:
            eliminated.add(loser)

    return sorted(team for team in teams if team not in eliminated)


teams = ["A", "B", "C"]

results = [
    ("A", "B", "B"),  # A loses (A=1)
    ("A", "C", "C"),  # A loses again - A eliminated
    ("A", "B", "A"),  # skipped (A eliminated)
    ("B", "C", "C"),  # B loses (B=1)
    ("B", "C", "C")   # B loses again - B eliminated
]

print(solve_c3(teams, results))