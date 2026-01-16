"""
File Name: prism_splitter_V2

Written By: CacaSparklez

Description:

Last Updated: 12/21/2025

Notes: 
            It it possible to identify a prism by soley it's oposing verticies. This is because if you take the
        distances between each x-coordinate y-coordinate and z-coordinate you can identify the coordinate of every
        corner of the prism. This is why the beginning the code asks for two coordinates and checks that the volume
        is greater than 0 (Ensures a valid prism).
            There are two ways to split a prism, on multiple axis or one axis. If you want to split a prism into an
        odd number of pieces you can only split the prism on one axis. If you split into an even number of pieces you
        can split on more than one axis. 
            To code this I split this algorithm into two pieces: odd and even. The Odd section just makes n-1 number of 
        cuts on the longest axis of the prism.
        The Even section only makes cuts on two axis. The number of cuts on each axis is determined by the number n's 
        factor tree. For example: the number 8 has a factor tree of 2x2x2 so 2-1 cuts are made on each axis. The number 
        14 has a factor tree of 7x2x1 but we will ignore the 1 in this case and make 7-1 cuts on one axiz and 2-1 cuts 
        on another.
            Because this is written for Minecraft. The quardinates are rounded at the very end (we cannot generate half 
        a block) 
            Also this program uses a library called litemapy to work with litematic files in python.
"""

import logging
from litemapy import Schematic, Region
from pathlib import Path


logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")


schem = Schematic.load("ISHKALAN_Test.litematic")
orig = next(iter(schem.regions.values()))

x1, y1, z1 = orig.minx(), orig.miny(), orig.minz()
x2, y2, z2 = orig.maxx(), orig.maxy(), orig.maxz()


# Requests Number of Splits Input
n = int(input("Number of quadrants: "))
while n <= 1:
    print("Number must be positive and greater than 1")
    n = int(input("Number of quadrants: "))

# Prism Dimensions
length = abs(x2-x1)
width = abs(y2-y1)
height = abs(z2-z1)

prism_volume = length * width * height

# Prism Dimensions
length = abs(x2-x1)
width = abs(y2-y1)
height = abs(z2-z1)

prism_volume = length * width * height


def normalize_opposing_vertices(v1, v2):
    return (
        (min(v1[0], v2[0]), min(v1[1], v2[1]), min(v1[2], v2[2])),
        (max(v1[0], v2[0]), max(v1[1], v2[1]), max(v1[2], v2[2]))
    )

# Round to nearest whole number (for Minecraft)
def round_vertex(v):
    return (
        int(round(v[0])),
        int(round(v[1])),
        int(round(v[2]))
    )

"""
ODD SECTION
"""
def normalize_opposing_vertices(v1, v2):
    return (
        (min(v1[0], v2[0]), min(v1[1], v2[1]), min(v1[2], v2[2])),
        (max(v1[0], v2[0]), max(v1[1], v2[1]), max(v1[2], v2[2]))
    )

def round_vertex(v):
    return (
        int(round(v[0])),
        int(round(v[1])),
        int(round(v[2]))
    )

def generate_grid(delta, start):
    step = delta / n
    grid = []
    i = 0
    while i <= n:
        grid.append(start + i * step)
        i += 1
    return grid


sub_prism_verticies = []

if n % 2 != 0:
    if abs(x2-x1) >= abs(y2-y1) and abs(x2-x1) >= abs(z2-z1):
        grid = generate_grid(x2-x1, x1)
        i = 0
        while i < n:
            a0 = grid[i]
            a1 = grid[i + 1]
            v1 = (a0, y1, z1)
            v2 = (a1, y2, z2)
            min_vertex, max_vertex = normalize_opposing_vertices(v1, v2)
            sub_prism_verticies.append((round_vertex(min_vertex), round_vertex(max_vertex)))
            i += 1

    elif abs(y2-y1) >= abs(x2-x1) and abs(y2-y1) >= abs(z2-z1):
        grid = generate_grid(y2-y1, y1)
        i = 0
        while i < n:
            a0 = grid[i]
            a1 = grid[i + 1]
            v1 = (x1, a0, z1)
            v2 = (x2, a1, z2)
            min_vertex, max_vertex = normalize_opposing_vertices(v1, v2)
            sub_prism_verticies.append((round_vertex(min_vertex), round_vertex(max_vertex)))
            i += 1

    else:
        grid = generate_grid(z2-z1, z1)
        i = 0
        while i < n:
            a0 = grid[i]
            a1 = grid[i + 1]
            v1 = (x1, y1, a0)
            v2 = (x2, y2, a1)
            min_vertex, max_vertex = normalize_opposing_vertices(v1, v2)
            sub_prism_verticies.append((round_vertex(min_vertex), round_vertex(max_vertex)))
            i += 1


print(sub_prism_verticies)


"""
EVEN SECTION 
"""
if n % 2 == 0:
    # pick a factorization a*b = n (smallest factor)
    a = None
    i = 2
    while i <= int(n**0.5):
        if n % i == 0:
            a = i
            break
        i += 1

    if a is None:
        a = 2
    b = n // a

    # x grid lines
    delta_x = x2 - x1
    x_step = delta_x / a
    x_coords_even = []
    ix = 0
    while ix <= a:
        x_coords_even.append(x1 + ix * x_step)
        ix += 1

    # z grid lines
    delta_z = z2 - z1
    z_step = delta_z / b
    z_coords_even = []
    iz = 0
    while iz <= b:
        z_coords_even.append(z1 + iz * z_step)
        iz += 1

    print("Even split factors (x pieces, z pieces):", a, b)

    ix = 0
    while ix < a:
        iz = 0
        while iz < b:
            x0, x1_ = x_coords_even[ix], x_coords_even[ix + 1]
            z0, z1_ = z_coords_even[iz], z_coords_even[iz + 1]

            v1 = (x0, y1, z0)
            v2 = (x1_, y2, z1_)

            v_min, v_max = normalize_opposing_vertices(v1, v2)
            sub_prism_verticies.append(
                (round_vertex(v_min), round_vertex(v_max))
            )

            iz += 1
        ix += 1

    print(sub_prism_verticies)


"""
Chat wrote the file name bit I had no idea how to do that shi
"""
out_dir = Path("schematics")
out_dir.mkdir(exist_ok=True)

reg_schem = []

for i, (vmin, vmax) in enumerate(sub_prism_verticies, start=1):
    # vmin and vmax are opposing corners (already rounded)
    xmin, ymin, zmin = vmin
    xmax, ymax, zmax = vmax

    # Create a Region whose local (0,0,0) corresponds to world (xmin,ymin,zmin)
    region = Region(xmin, ymin, zmin, xmax - xmin + 1, ymax - ymin + 1, zmax - zmin + 1)

    schem_piece = Schematic()
    schem_piece.regions["Region"] = region

    copied = 0
    for x in range(xmin, xmax + 1):
        for y in range(ymin, ymax + 1):
            for z in range(zmin, zmax + 1):
                bs = orig[x, y, z]
                if bs is not None:
                    region[x - xmin, y - ymin, z - zmin] = bs
                    copied += 1

    filename = out_dir / f"file_{i:03}.litematic"
    schem_piece.save(filename)

    logging.info(f"Saved {filename} with {copied} blocks")

    reg_schem.append(schem_piece)


