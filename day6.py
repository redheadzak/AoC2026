# %% Part 1 (Try 1)
data = """
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
""".strip()

nodes = {}
corners = []

for d in data.split():
    small = d.split('-')
    a = small[0]
    b = small[1].split(',')
    if a in nodes:
        nodes[a].extend(b)
    else:
        nodes[a] = b
    for bb in b:
        if bb in nodes:
            nodes[bb].append(a)
        else:
            nodes[bb] = [a]

for k, n in nodes.items():
    if len(n) == 2:
        corners.append(k)
print(corners)
weights = [{},{},{},{}]
for i, c in enumerate(corners):
    weights[i] = {c: 0}
    heap = [(c, 0, [c])]
    while heap:
        work = heap.pop()
        depth = work[1] + 1
        for n in nodes[work[0]]:
            if n in work[2]:
                continue
            if n in weights[i]:
                weights[i][n] = min(weights[i][n], depth)
            else:
                weights[i][n] = depth
            history = work[2].copy()
            history.append(n)
            heap.append((n, depth, history))
print(weights)
for w in nodes:
    if all(weights[i][w] == weights[0][w] for i in range(4)):
        center = w
print(center)


# %% Part 1 (try 2)
data = """
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
""".strip()

nodes = {}
corners = []

for d in data.split():
    small = d.split('-')
    a = small[0]
    b = small[1].split(',')
    if a in nodes:
        nodes[a].extend(b)
    else:
        nodes[a] = b
    for bb in b:
        if bb in nodes:
            nodes[bb].append(a)
        else:
            nodes[bb] = [a]

for k, n in nodes.items():
    if len(n) == 2:
        corners.append(k)
print(corners)
print(f'{len(nodes)} | {len(nodes) ** .5}')

weights = [{},{},{},{}]

for i, c in enumerate(corners):
    print(f'starting corner {i},{c}')
    to_go = set(nodes)
    working = {c}
    depth = 0
    weights[i] = {c: 0}
    while to_go:
        depth += 1
        next = set()
        print(f'depth {depth} | {working}')
        for a in working:
            neighbors = nodes[a]
            for n in neighbors:
                if n in to_go:
                    weights[i][n] = depth
                    next.add(n)
            to_go.remove(a)
        working = next

print(weights)
for w in nodes:
    if all(weights[i][w] == weights[0][w] for i in range(4)):
        center = w
print(center)


# %% Part 1 (real)
data = ''
with open('data/day6', 'r') as file:
    data = file.read().strip()

nodes = {}
corners = []

for d in data.split():
    small = d.split('-')
    a = small[0]
    b = small[1].split(',')
    if a in nodes:
        nodes[a].extend(b)
    else:
        nodes[a] = b
    for bb in b:
        if bb in nodes:
            nodes[bb].append(a)
        else:
            nodes[bb] = [a]

for k, n in nodes.items():
    if len(n) == 2:
        corners.append(k)
print(corners)
print(f'{len(nodes)} | {len(nodes) ** .5}')

weights = [{},{},{},{}]

for i, c in enumerate(corners):
    print(f'starting corner {i},{c}')
    to_go = set(nodes)
    working = {c}
    depth = 0
    weights[i] = {c: 0}
    while to_go:
        depth += 1
        next = set()
        for a in working:
            neighbors = nodes[a]
            for n in neighbors:
                if n in to_go:
                    weights[i][n] = depth
                    next.add(n)
            to_go.remove(a)
        working = next

for w in nodes:
    if all(weights[i][w] == weights[0][w] for i in range(4)):
        center = w
print(center)


# %% Part 2 (try 1)

from time import perf_counter

def format_duration(seconds):
    units = [
        ("day", 86400),
        ("hour", 3600),
        ("min", 60),
        ("sec", 1),
        ("ms", 1e-3),
        ("µs", 1e-6),
        ("ns", 1e-9),
    ]

    remaining = seconds
    parts = []

    for name, size in units:
        value = int(remaining // size)
        if value:
            parts.append(f"{value} {name}")
            remaining -= value * size
            if len(parts) == 2:
                break

    return " ".join(parts) if parts else "0 ns"

start = perf_counter()

import numpy as np
data = """
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
""".strip()

def index_to_remove(arr):
    seen = set()

    for i, value in enumerate(arr):
        if value in seen:
            return arr.index(value)

        seen.add(value)

    raise IndexError

def print_grid(grid):
    inverted = {value: key for key, value in grid.items()}

    side = int(len(inverted) ** .5)
    for y in range(side):
        for x in range(side):
            print(f'{int(inverted[(x,y)]):04d}', end='')
            if x < side - 1:
                print('-', end='')
        print()
        if y < side - 1:
            for x in range(side):
                print(f'  |  ', end='')
            print()

def translate_terms(p1,p2,p3,pp1,pp2,pp3):
    uv = (p2[0] - p1[0], p2[1] - p1[1])
    vv = (p3[0] - p1[0], p3[1] - p1[1])

    uvp = (pp2[0] - pp1[0], pp2[1] - pp1[1])
    vvp = (pp3[0] - pp1[0], pp3[1] - pp1[1])
    determinate = uv[0] * vv[1] - uv[1] * vv[0]
    a = (uvp[0] * vv[1] - vvp[0] * uv[1]) // determinate
    b = (vvp[0] * uv[0] - uvp[0] * vv[0]) // determinate
    c = (uvp[1] * vv[1] - vvp[1] * uv[1]) // determinate
    d = (vvp[1] * uv[0] - uvp[1] * vv[0]) // determinate
    t = (pp1[0] - (a * p1[0] + b * p1[1]),
         pp1[1] - (c * p1[0] + d * p1[1]))
    return {'a': a,'b': b,'c': c,'d': d,'t': t}

coords_start = {'1': (11,20), '2': (10,22), '3': (12,20)}

nodes = {}
corners = []

for d in data.split():
    small = d.split('-')
    a = small[0]
    b = small[1].split(',')
    if a in nodes:
        nodes[a].extend(b)
    else:
        nodes[a] = b
    for bb in b:
        if bb in nodes:
            nodes[bb].append(a)
        else:
            nodes[bb] = [a]

for k, n in nodes.items():
    if len(n) == 2:
        corners.append(k)

side = int(len(nodes) ** .5)

weights = [{},{},{},{}]

for i, c in enumerate(corners):
    to_go = set(nodes)
    working = {c}
    depth = 0
    weights[i] = {c: 0}
    while to_go:
        depth += 1
        next = set()
        for a in working:
            neighbors = nodes[a]
            for n in neighbors:
                if n in to_go:
                    weights[i][n] = depth
                    next.add(n)
            to_go.remove(a)
        working = next

final = {}
for a in weights[0]:
    final[a] = [weights[i][a] for i in range(4)]

final_coords = {}

anchor = corners[0]

opposite_i = max(
    range(len(corners)),
    key=lambda i: final[anchor][i]
)
adjacent = [i for i in range(4) if i not in (0, opposite_i)]
order = [0, adjacent[0], adjacent[1], opposite_i]

for key, dis in final.items():
    d_tl, d_tr, d_bl, d_br = [dis[i] for i in order]

    x = (d_tl + d_bl - (side - 1)) // 2
    y = (d_tl + d_tr - (side - 1)) // 2
    final_coords[key] = (x,y)


print(f'{len(nodes)} | {side}x{side}')
print(f'Corners: {[corners[i] for i in order]}')
print_grid(final_coords)
print(coords_start)

t = translate_terms(final_coords['1'],
                    final_coords['2'],
                    final_coords['3'],
                    coords_start['1'],
                    coords_start['2'],
                    coords_start['3'])

new_point = (t['a'] * final_coords['7'][0] + t['b'] * final_coords['7'][1] + t['t'][0],
             t['c'] * final_coords['7'][0] + t['d'] * final_coords['7'][1] + t['t'][1])

print(new_point)

elapsed = perf_counter() - start
print(f"Execution time: {format_duration(elapsed)}")


# %% Part 2 (real)
from time import perf_counter

def format_duration(seconds):
    units = [
        ("day", 86400),
        ("hour", 3600),
        ("min", 60),
        ("sec", 1),
        ("ms", 1e-3),
        ("µs", 1e-6),
        ("ns", 1e-9),
    ]

    remaining = seconds
    parts = []

    for name, size in units:
        value = int(remaining // size)
        if value:
            parts.append(f"{value} {name}")
            remaining -= value * size
            if len(parts) == 2:
                break

    return " ".join(parts) if parts else "0 ns"

start = perf_counter()

data = ''
with open('data/day6', 'r') as file:
    data = file.read().strip()

def index_to_remove(arr):
    seen = set()

    for i, value in enumerate(arr):
        if value in seen:
            return arr.index(value)

        seen.add(value)

    raise IndexError

def print_grid(grid):
    inverted = {value: key for key, value in grid.items()}

    side = int(len(inverted) ** .5)
    for y in range(side):
        for x in range(side):
            print(f'{int(inverted[(x,y)]):04d}', end='')
            if x < side - 1:
                print('-', end='')
        print()
        if y < side - 1:
            for x in range(side):
                print(f'  |  ', end='')
            print()

def translate_terms(p1,p2,p3,pp1,pp2,pp3):
    uv = (p2[0] - p1[0], p2[1] - p1[1])
    vv = (p3[0] - p1[0], p3[1] - p1[1])

    uvp = (pp2[0] - pp1[0], pp2[1] - pp1[1])
    vvp = (pp3[0] - pp1[0], pp3[1] - pp1[1])
    determinate = uv[0] * vv[1] - uv[1] * vv[0]
    a = (uvp[0] * vv[1] - vvp[0] * uv[1]) // determinate
    b = (vvp[0] * uv[0] - uvp[0] * vv[0]) // determinate
    c = (uvp[1] * vv[1] - vvp[1] * uv[1]) // determinate
    d = (vvp[1] * uv[0] - uvp[1] * vv[0]) // determinate
    t = (pp1[0] - (a * p1[0] + b * p1[1]),
         pp1[1] - (c * p1[0] + d * p1[1]))
    return {'a': a,'b': b,'c': c,'d': d,'t': t}

coords_start = {'1': (47,30), '2': (29,59), '3': (56,35)}

nodes = {}
corners = []

for d in data.split():
    small = d.split('-')
    a = small[0]
    b = small[1].split(',')
    if a in nodes:
        nodes[a].extend(b)
    else:
        nodes[a] = b
    for bb in b:
        if bb in nodes:
            nodes[bb].append(a)
        else:
            nodes[bb] = [a]

for k, n in nodes.items():
    if len(n) == 2:
        corners.append(k)

side = int(len(nodes) ** .5)

weights = [{},{},{},{}]

for i, c in enumerate(corners):
    to_go = set(nodes)
    working = {c}
    depth = 0
    weights[i] = {c: 0}
    while to_go:
        depth += 1
        next = set()
        for a in working:
            neighbors = nodes[a]
            for n in neighbors:
                if n in to_go:
                    weights[i][n] = depth
                    next.add(n)
            to_go.remove(a)
        working = next

final = {}
for a in weights[0]:
    final[a] = [weights[i][a] for i in range(4)]

final_coords = {}

anchor = corners[0]

opposite_i = max(
    range(len(corners)),
    key=lambda i: final[anchor][i]
)
adjacent = [i for i in range(4) if i not in (0, opposite_i)]
order = [0, adjacent[0], adjacent[1], opposite_i]

for key, dis in final.items():
    d_tl, d_tr, d_bl, d_br = [dis[i] for i in order]

    x = (d_tl + d_bl - (side - 1)) // 2
    y = (d_tl + d_tr - (side - 1)) // 2
    final_coords[key] = (x,y)


print(f'{len(nodes)} | {side}x{side}')
print(f'Corners: {[corners[i] for i in order]}')
print_grid(final_coords)
print(coords_start)

t = translate_terms(final_coords['1'],
                    final_coords['2'],
                    final_coords['3'],
                    coords_start['1'],
                    coords_start['2'],
                    coords_start['3'])

lookup = '2026'
new_point = (t['a'] * final_coords[lookup][0] + t['b'] * final_coords[lookup][1] + t['t'][0],
             t['c'] * final_coords[lookup][0] + t['d'] * final_coords[lookup][1] + t['t'][1])

print(new_point)

elapsed = perf_counter() - start
print(f"Execution time: {format_duration(elapsed)}")
