# %% Part 1 test
import math

data = """
abcde
""".strip()

test_len = 'abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc'
final_len = 'dceacbed'

START = 60
LENGTH = 8

temp = data
i = 0
while len(temp) < START + LENGTH:
    temp += temp[i:i + i + 1][::-1]
    i += 1

print(temp)
print(f'{"MATCH" if test_len == temp else "NO"}')

check_len = temp[START - 1:START + LENGTH - 1]
print(check_len)
print(f'{"MATCH" if check_len == final_len else "NO"}')


# %% Part 1 final

"""
Seed: krtmwjgn
Password start: 1268
Password length: 16
"""

data = """
krtmwjgn
""".strip()

START = 1268
LENGTH = 16

temp = data
i = 0
while len(temp) < START + LENGTH:
    temp += temp[i:i + i + 1][::-1]
    i += 1

print(temp)

check_len = temp[START - 1:START + LENGTH - 1]
print(check_len)


# %% Part 2 test 1

data = """
54321
""".strip()


START = 20000
LENGTH = 8

def run_pt2():
    temp = data
    i = 0

    a = set()
    lis = []

    from tqdm import tqdm
    with tqdm() as pbar:
        while len(temp) < START + LENGTH:
            a.add(len(temp))
            t = temp[i:i + i + 1][::-1]
            #print(p)
            lis.append(t)
            temp += t
            i += 1
            pbar.update(len(temp))

    #print(''.join(['|' if i in a else aa for i, aa in enumerate(temp)]))

    print(f'xxxx\t{" " * (len(lis) * 2 - len(data) + 1) + data[::-1]}')
    for i, aa in enumerate(lis):
        print(f'{i:04d}\t{" " * (2*(len(lis) - i)) + aa}')
    print('-' * 60)

    for i, aa in enumerate(lis):
        print(f'{i:04d}\t{" " * (2*(len(lis) - i)) + aa[:2]}')
