# game plan
# do a convolution with 1 on the corners
# If all of the corners match, the convolution should be 4
# Count the number of 4s

import numpy as np
from scipy.signal import fftconvolve

with open("day3input.txt", 'r') as f:
    m = [line.strip() for line in f if line.strip()]

row_widths = {len(row) for row in m}
if len(row_widths) != 1:
    raise ValueError(f"Input rows must all have the same width; found widths {sorted(row_widths)}")

nmap = []
for i in m:
    nmap.append(list(map(lambda x: int(x=="#") , i)))

intmap = np.array(nmap)


def count_corner_squares(grid):
    height, width = grid.shape
    counts = {}

    for side in range(2, min(height, width) + 1):
        corners = np.zeros((side, side), dtype=int)
        corners[0, 0] = corners[0, -1] = corners[-1, 0] = corners[-1, -1] = 1

        corner_hits = np.rint(fftconvolve(grid, corners, mode="valid"))
        counts[side] = int(np.count_nonzero(corner_hits == 4))

    return counts


print(intmap)
t = 0 
for side, count in count_corner_squares(intmap).items():
    print(f"{side}x{side} squares: {count}")
    t += count

print(f"Total squares: {t}")