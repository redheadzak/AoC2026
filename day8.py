# %% Part 1 test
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