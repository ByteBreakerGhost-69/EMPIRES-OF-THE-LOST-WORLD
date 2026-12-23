#!/usr/bin/env python3
"""ADR-012 (PROPOSED) reference functions for the Minecraft block grid. Pure functions; reads and writes nothing.

Continuous space: block i covers [i, i+1) and its centre is i + 0.5. Axes: +X east, +Z south. World = local + (21500, -5000).
Axis direction (ADR-005): 1 block west for every 26 blocks north, exactly rational, 2.2026 degrees. No float is needed to rasterise."""
import math
OFFSET = (21500, -5000); RUN = 26; NORM2 = RUN*RUN+1                               # 677 is prime, so sqrt(677) is irrational and no block centre can lie on an edge
def snap(x):
    """Nearest grid line for an edge or length: floor(x + 0.5). Same result in every frame that differs by whole blocks."""
    return math.floor(x+.5)
def block_of(x):
    """Block that contains a continuous point: floor(x), as Minecraft does."""
    return math.floor(x)
def centre_of(block): return block+.5
def bounds(anchor, size):
    """Min-inclusive, max-exclusive bounds of an unrotated footprint whose centre is the block `anchor`. Odd sizes only."""
    if size < 1 or size % 2 == 0: raise ValueError(f'centred footprint needs an odd size, got {size}')
    return anchor-(size-1)//2, anchor+(size+1)//2
def bounds_from_edge(edge, size):
    """Bounds when one face is fixed instead of the centre, for example the wall face at Z 5483. Any size."""
    return edge, edge+size
def anchor_of(lo, hi):
    if (hi-lo) % 2 == 0: raise ValueError('an even footprint has no centre block')
    return (lo+hi-1)//2
def to_world(x, z): return x+OFFSET[0], z+OFFSET[1]
def to_local(x, z): return x-OFFSET[0], z-OFFSET[1]
def axis_column(anchor, z):
    """Block column of the main axis in block row z, for an axis through the centre of block `anchor`. Integers only."""
    return anchor[0]+(2*(z-anchor[1])+RUN)//(2*RUN)                                  # equals floor(anchor + 0.5 + dz/26)
def inside(x, z, anchor, width, length, half=True):
    """Is the centre of block (x, z) inside the rotated rectangle? half=True: centre at the middle of block anchor; False: at its north-west corner."""
    h = 1 if half else 0; dx, dz = 2*x+1-(2*anchor[0]+h), 2*z+1-(2*anchor[1]+h)      # half blocks
    return (RUN*dx-dz)**2 <= width*width*NORM2 and (dx+RUN*dz)**2 <= length*length*NORM2
def row(z, anchor, width, length, half=True):
    """Filled run [lo, hi) of the rotated rectangle in block row z, or None. Exact: solves the integer inequalities with isqrt."""
    h = 1 if half else 0; dz = 2*z+1-(2*anchor[1]+h); a = math.isqrt(width*width*NORM2); b = math.isqrt(length*length*NORM2)
    lo = max(-((a-dz)//RUN), -(b+RUN*dz)); hi = min((a+dz)//RUN, b-RUN*dz)           # |26dx - dz| <= a and |dx + 26dz| <= b
    c = 2*anchor[0]+h-1; x0, x1 = -((-(lo+c))//2), (hi+c)//2                          # dx = 2x - c
    return (x0, x1+1) if x0 <= x1 else None
def raster(anchor, width, length, half=True):
    """All rows {z: (lo, hi)} of the rotated rectangle."""
    r = (width+RUN*length)//(2*math.isqrt(NORM2))+3; out = {}
    for z in range(anchor[1]-r, anchor[1]+r+1):
        q = row(z, anchor, width, length, half)
        if q: out[z] = q
    return out
