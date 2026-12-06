# %% Test
print('hello world')

# %% Part 1 (Try 1)
from itertools import product

def command(command, i) -> int:
    command = command.strip('[').strip(']')
    if '*' in command: # multiply
        n = int(command[1:])
        return i * n
    elif '/' in command: # dev
        n = int(command[1:])
        return int(i / n)
    elif '->' in command:
        a = command[:command.find('->')]
        b = command[command.find('->') + 2:]
        return int(str(i).replace(a, b))
    elif 'oct' == command:
        return int(oct(i)[2:])
    elif 'bksp' == command:
        s = str(i)[:-1]
        if len(s) == 0:
            s = '0'
        return int(s)
    return int(str(i) + str(command))

data = """
[9] [*9] [/2] [1->9] [oct] [bksp]
""".strip()

data_list = data.split(' ')

possible = {}

print('---Start---')
for i in range(4):
    for commands in product(data_list, repeat=i):
        number = 0
        for c in commands:
            number = command(c, number)
        if number not in possible:
            possible[number] = commands

for i, p in sorted(possible.items()):
    print(f'\t{i}: {"".join(p)}')
print(f'---Total: {sum(possible)}---')


# %% Part 1 (Real 1)
from itertools import product

def command(command, i) -> int:
    command = command.strip('[').strip(']')
    if '*' in command: # multiply
        n = int(command[1:])
        return i * n
    elif '/' in command: # dev
        n = int(command[1:])
        return int(i / n)
    elif '->' in command:
        a = command[:command.find('->')]
        b = command[command.find('->') + 2:]
        return int(str(i).replace(a, b))
    elif 'oct' == command:
        return int(oct(i)[2:])
    elif 'bksp' == command:
        s = str(i)[:-1]
        if len(s) == 0:
            s = '0'
        return int(s)
    return int(str(i) + str(command))

data = ''
with open('data/day5', 'r') as file:
    data = file.read().strip()

data_list = data.split(' ')

possible = {}

print('---Start---')
for i in range(4):
    for commands in product(data_list, repeat=i):
        number = 0
        for c in commands:
            number = command(c, number)
        if number not in possible:
            possible[number] = commands

#for i, p in sorted(possible.items()):
    #print(f'\t{i}: {"".join(p)}')
print(f'---Total: {sum(possible)}---')


# %% Part 2 (Try 1)
from itertools import product
from time import perf_counter
from tqdm import tqdm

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

def command(command, i) -> int:
    command = command.strip('[').strip(']')
    o = i
    if '*' in command: # multiply
        n = int(command[1:])
        o = i * n
    elif '/' in command: # dev
        n = int(command[1:])
        o = int(i / n)
    elif '->' in command:
        a = command[:command.find('->')]
        b = command[command.find('->') + 2:]
        o = int(str(i).replace(a, b))
    elif 'oct' == command:
        o = int(oct(i)[2:])
    elif 'bksp' == command:
        s = str(i)[:-1]
        if len(s) == 0:
            s = '0'
        o = int(s)
    else:
        o = int(str(i) + str(command))
    if len(str(o)) > 4:
        return i
    return o

start = perf_counter()

data = """
[9] [*9] [/2] [1->9] [oct] [bksp]
""".strip()

data_list = data.split(' ')

possible = {}

print('---Start---')
for i in range(12):
    total = len(data_list) ** i
    for commands in tqdm(
            product(data_list, repeat=i),
            total=total,
            desc=f"i={i}",
            leave=False,
            miniters=1000,
            mininterval=1.0,
        ):
        number = 0
        for c in commands:
            number = command(c, number)
        if number not in possible:
            possible[number] = commands

for i, p in sorted(possible.items()):
    print(f'\t{i}: {"".join(p)}')
print(f'---Total: {sum(possible)}---')
elapsed = perf_counter() - start
print(f"Execution time: {format_duration(elapsed)}")


# %% Part 2 (Try 2)
from itertools import product, chain
from time import perf_counter
from tqdm import tqdm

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

def rev_command(command, i) -> list[int]:
    command = command.strip('[').strip(']')
    o = i
    if '*' in command: # multiply
        n = int(command[1:])
        o = i / n
        if not o.is_integer():
            return [-1]
        o = int(o)
    elif '/' in command: # divide
        n = int(command[1:])
        o = int(i * n)
    elif '->' in command:
        a = command[:command.find('->')]
        b = command[command.find('->') + 2:]
        o = int(str(i).replace(b, a))
    elif 'oct' == command:
        s = str(i)
        try:
            o = int(str(i), 8)
        except ValueError:
            return[-1]
    elif 'bksp' == command:
        if len(str(i)) >= 4:
            return [-1]
        return [int(str(i) + str(a)) for a in range(10)]
    else:
        if str(i)[-1] == int(command):
            s = str(i)[:-1]
            if len(s) == 0:
                s = '0'
            o = int(s)
        else:
            return [-1]

    if len(str(o)) > 4:
        return [-1]
    return [o]

def combo_generator(i, max = -1):
    n = 1
    while n < max or max == -1:
        yield from product(i, repeat=n)
        n += 1

start = perf_counter()

data = """
[9] [*9] [/2] [1->9] [oct] [bksp]
""".strip()

MAX_TRIES = 7

data_list = data.split(' ')

possible = {0: [] }

print('---Start---')
for i in tqdm(range(1, 10000),
        miniters=1000,
        mininterval=1.0
    ):
    found = False
    for commands in combo_generator(data_list, max=MAX_TRIES):
        ii = [i]
        #print(f'{commands}')
        for c in commands:
            o = []
            for iii in ii:
                out = rev_command(c, iii)
                if 0 in out:
                    found = True;
                    break
                if out[0] == -1:
                    print(f'{i} {commands} {c} {out}')
                    break
                o.append(out)
            ii = list(chain.from_iterable(o))
            print(ii)
            if found:
                break
        if found:
            possible[i] = list(commands)
            break


for i, p in sorted(possible.items()):
    print(f'\t{i}: {"".join(p)}')
print(f'---Total: {sum(possible)}---')
elapsed = perf_counter() - start
print(f"Execution time: {format_duration(elapsed)}")


# %% Part 2 (Try 3)
from itertools import product, chain
from time import perf_counter
from tqdm import tqdm
import copy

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

def command(command: str, i: int) -> int:
    command = command.strip('[').strip(']')
    o = i
    if '*' in command: # multiply
        n = int(command[1:])
        o = i * n
    elif '/' in command: # dev
        n = int(command[1:])
        o = int(i / n)
    elif '->' in command:
        a = command[:command.find('->')]
        b = command[command.find('->') + 2:]
        o = int(str(i).replace(a, b))
    elif 'oct' == command:
        o = int(oct(i)[2:])
    elif 'bksp' == command:
        s = str(i)[:-1]
        if len(s) == 0:
            s = '0'
        o = int(s)
    else:
        o = int(str(i) + str(command))
    if len(str(o)) > 4:
        return -1
    return o



start = perf_counter()

MAX_TRIES = 2500

data = ("""
[9] [*9] [/2] [1->9] [oct] [bksp]
""".strip(), 35332647)

data_list = data[0].split(' ')

possible = {0: []}

def run_command(current_list: list, running: int, depth: int):
    depth += 1
    if depth > MAX_TRIES:
        return
    #print(current_list)
    for c in data_list:
        val = command(c, running)
        if val == -1 or val in possible:
            continue
        else:
            possible[val] = current_list.copy()
            possible[val].append(c)
            run_command(possible[val], val, depth)

def run_command_stack(current_list: list, running: int, depth: int):
    stack = [(current_list, running, depth)]

    while stack:
        current_list, running, depth = stack.pop()
        depth += 1

        if depth > MAX_TRIES:
            raise RuntimeError(f"Search exceeded MAX_TRIES ({MAX_TRIES})")
            continue

        for c in data_list:
            val = command(c, running)
            if val == -1 or val in possible:
                continue

            next_list = current_list.copy()
            next_list.append(c)
            possible[val] = next_list

            stack.append((next_list, val, depth))


run_command_stack([], 0, 0)

#for i in possible:
#    print(f'\t{i}: {len(possible[i])}')
print(f'{possible[1]}')
t = 0
for c in possible[1]:
    t = command(c, t)
    print(f'{t} ', end='')
print()
print(f'---Total: {sum(possible)} | {data[1]} | {"PASS" if sum(possible) == data[1] else "FAIL"}---')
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

def command(command: str, i: int) -> int:
    command = command.strip('[').strip(']')
    o = i
    if '*' in command: # multiply
        n = int(command[1:])
        o = i * n
    elif '/' in command: # dev
        n = int(command[1:])
        o = int(i / n)
    elif '->' in command:
        a = command[:command.find('->')]
        b = command[command.find('->') + 2:]
        o = int(str(i).replace(a, b))
    elif 'oct' == command:
        o = int(oct(i)[2:])
    elif 'bksp' == command:
        s = str(i)[:-1]
        if len(s) == 0:
            s = '0'
        o = int(s)
    else:
        o = int(str(i) + str(command))
    if len(str(o)) > 4:
        return -1
    return o

start = perf_counter()

MAX_TRIES = 2500

data = ''
with open('data/day5', 'r') as file:
    data = file.read().strip()

data_list = data.split(' ')

possible = {0: []}

def run_command_stack(current_list: list, running: int, depth: int):
    stack = [(current_list, running, depth)]

    while stack:
        current_list, running, depth = stack.pop()
        depth += 1

        if depth > MAX_TRIES:
            raise RuntimeError(f"Search exceeded MAX_TRIES ({MAX_TRIES})")
            continue

        for c in data_list:
            val = command(c, running)
            if val == -1 or val in possible:
                continue

            next_list = current_list.copy()
            next_list.append(c)
            possible[val] = next_list

            stack.append((next_list, val, depth))

run_command_stack([], 0, 0)

print(f'---Total: {sum(possible)}---')
elapsed = perf_counter() - start
print(f"Execution time: {format_duration(elapsed)}")
