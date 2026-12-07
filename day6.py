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
print(f'{len(nodes)} | {side}x{side}')

weights = [{},{},{},{}]

print(corners)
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
print([final[jj] for jj in corners])
final_coords = {}
print(final)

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
print(final_coords)
print_grid(final_coords)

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

import numpy as np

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
print(f'{len(nodes)} | {side}x{side}')

weights = [{},{},{},{}]

print(corners)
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
print([final[jj] for jj in corners])
final_coords = {}
for c in corners:
    j = index_to_remove(final[c])
    matrixs = {}
    drop_index = j
    a = np.array(final[c][:drop_index] + final[c][drop_index + 1:])
    print(a, end =' ')
    for b, v in final.items():
        matrixs[b] = int(np.dot(a, np.array(v[:drop_index] + v[drop_index + 1:])))

    sorted_dict = sorted(matrixs, key=matrixs.get, reverse=True)
    #print(matrixs)
    final_coords[c] = {}
    side = int(len(nodes) ** .5)
    i = 0
    for x in range(side):
        for y in range(side):
            final_coords[c][sorted_dict[i]] = (x,y)
            i += 1
print()

print_grid(final_coords[corners[0]])

dx=0
dy=0
cc = 'c'
temp_c = [c for c in coords_start]
for c in corners:
    dx = final_coords[c]['1'][0] - coords_start['1'][0]
    dy = final_coords[c]['1'][1] - coords_start['1'][1]
    if final_coords[c]['2'][0] - coords_start['2'][0] == dx and final_coords[c]['2'][1] - coords_start['2'][1] == dy \
        and final_coords[c]['3'][0] - coords_start['3'][0] == dx and final_coords[c]['3'][1] - coords_start['3'][1] == dy:
            cc = c
            break


to_find = '2026'
print((final_coords[cc][to_find][0] - dx, final_coords[cc][to_find][1] - dy))
elapsed = perf_counter() - start
print(f"Execution time: {format_duration(elapsed)}")
