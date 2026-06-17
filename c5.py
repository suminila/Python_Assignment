# TWIST: Use BFS with paired teleports that instantly transfer between matching lowercase-letter cells
# TRACE: S(0,0) -> (0,1) -> b(0,2) => b(2,0); E remains unreachable due to ### barrier, so return -1
from collections import deque, defaultdict
 
def solve_c5(grid):

    rows = len(grid)

    cols = len(grid[0])
 
    teleports = defaultdict(list)

    start = end = None

    for r in range(rows):

        for c in range(cols):

            ch = grid[r][c]
 
            if ch == 'S':

                start = (r, c)
 
            elif ch == 'E':

                end = (r, c)
 
            elif ch.islower():

                teleports[ch].append((r, c))
 
    q = deque([(start[0], start[1], 0)])

    visited = {start}
 
    while q:

        r, c, steps = q.popleft()
 
        if (r, c) == end:

            return steps

        for dr, dc in [(1,0), (-1,0), (0,1), (0,-1)]:

            nr, nc = r + dr, c + dc
 
            if 0 <= nr < rows and 0 <= nc < cols:

                if grid[nr][nc] != '#' and (nr, nc) not in visited:
 
                    visited.add((nr, nc))
 
                    # Teleport handling

                    if grid[nr][nc].islower():

                        letter = grid[nr][nc]
 
                        # Find the other teleport with same letter

                        for tr, tc in teleports[letter]:

                            if (tr, tc) != (nr, nc):

                                nr, nc = tr, tc

                                break
 
                    q.append((nr, nc, steps + 1))
 
    return -1

grid = [

    "S.b",

    "###",

    "b.E"

]
 
print(solve_c5(grid))
 