import numpy as np
from itertools import combinations

with open("day3input.txt", 'r') as f:
    m = [line.strip() for line in f if line.strip()]

row_widths = {len(row) for row in m}
if len(row_widths) != 1:
    raise ValueError(f"Input rows must all have the same width; found widths {sorted(row_widths)}")

nmap = []
for i in m:
    nmap.append(list(map(lambda x: int(x=="#") , i)))

intmap = np.array(nmap)


def count_squares(grid):
    points = {tuple(map(int, point)) for point in np.argwhere(grid == 1)}
    count = 0

    for (r1, c1), (r2, c2) in combinations(sorted(points), 2):
        dr = r2 - r1
        dc = c2 - c1
        if (dr - dc) % 2:
            continue

        row_sum = r1 + r2
        col_sum = c1 + c2
        other_corner1 = ((row_sum - dc) // 2, (col_sum + dr) // 2)
        other_corner2 = ((row_sum + dc) // 2, (col_sum - dr) // 2)

        if other_corner1 in points and other_corner2 in points:
            count += 1

    return count // 2


print(f"Total squares: {count_squares(intmap)}")