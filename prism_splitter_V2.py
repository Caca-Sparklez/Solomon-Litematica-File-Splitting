"""
File Name: prism_splitter_V2

Written By: CacaSparklez

Description:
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
    
"""
# Requests Coordinate Inputs (Verticies of Prism)
x1 = int(input("Input first x coord: "))
y1 = int(input("Input first y coord: "))
z1 = int(input("Input first z coord: "))

x2 = int(input("Input second x coord: "))
y2 = int(input("Input second y coord: "))
z2 = int(input("Input second z coord: "))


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

#Volume must be greater than 0
while prism_volume <= 0:
    print("Volume must be greater than 0")
    x1 = int(input("Input first x coord: "))
    y1 = int(input("Input first y coord: "))
    z1 = int(input("Input first z coord: "))

    x2 = int(input("Input second x coord: "))
    y2 = int(input("Input second y coord: "))
    z2 = int(input("Input second z coord: "))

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




# ========Chat GPT=========
# TEMPORARY VISUALIZATION SECTION
# =========================

import matplotlib.pyplot as plt
from itertools import product

def get_prism_corners(vmin, vmax):
    """Return all 8 corners of a rectangular prism from opposing vertices."""
    return list(product(
        [vmin[0], vmax[0]],
        [vmin[1], vmax[1]],
        [vmin[2], vmax[2]]
    ))

# Collect all points to visualize
points = set()

# Original user-input opposing vertices
points.add((x1, y1, z1))
points.add((x2, y2, z2))

# Points generated by the algorithm
for vmin, vmax in sub_prism_verticies:
    points.add(tuple(vmin))
    points.add(tuple(vmax))
    for corner in get_prism_corners(vmin, vmax):
        points.add(tuple(corner))

# Convert to lists for plotting
xs = [p[0] for p in points]
ys = [p[1] for p in points]
zs = [p[2] for p in points]

# Create 3D scatter plot
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

# Plot all generated points
ax.scatter(xs, ys, zs)

# Highlight original input vertices
ax.scatter(
    [x1, x2],
    [y1, y2],
    [z1, z2],
    s=100
)

# Draw wireframe boxes for each sub-prism
for vmin, vmax in sub_prism_verticies:
    corners = get_prism_corners(vmin, vmax)
    for i in range(len(corners)):
        for j in range(i + 1, len(corners)):
            if sum(corners[i][k] != corners[j][k] for k in range(3)) == 1:
                ax.plot(
                    [corners[i][0], corners[j][0]],
                    [corners[i][1], corners[j][1]],
                    [corners[i][2], corners[j][2]]
                )

ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")
ax.set_title(f"Prism Split Visualization | n={n} | sub-prisms={len(sub_prism_verticies)}")

# Keep scale roughly equal so prisms look correct
try:
    ax.set_box_aspect((
        max(xs) - min(xs),
        max(ys) - min(ys),
        max(zs) - min(zs)
    ))
except Exception:
    pass

plt.show()
