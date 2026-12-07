# %% Day 7 | Part 1 | Test
from abc import ABC, abstractmethod

data = """
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
""".strip()


class Node(ABC):
    def __init__(self, command: str):
        self.command = command
        parse = command.split()
        self.key = parse[0]

    @abstractmethod
    def execute(self, full_list) -> tuple[int, int]:
        pass


class NodeAt(Node):
    def __init__(self, command: str):
        super().__init__(command)
        parse = command.split()
        tu = parse[3].split(',')
        self.loc = (int(tu[0]), int(tu[1]))

    def execute(self, full_list : dict[str, Node]) -> tuple[int, int]:
        print(f'{self.key}|{self.command}')
        return self.loc


class NodeFrom(Node):
    def __init__(self, command: str):
        super().__init__(command)
        parse = command.split()
        tu = parse[2].split(',')
        self.mov = (int(tu[0]), int(tu[1]))
        self.fro = parse[4]


    def execute(self, full_list : dict[str, Node]) -> tuple[int, int]:
        past = full_list[self.fro].execute(full_list)
        print(f'{self.key}|{self.command}')
        return past[0] + self.mov[0], past[1] + self.mov[1]


class NodeBetween(Node):
    def __init__(self, command: str):
        super().__init__(command)
        parse = command.split()
        self.fro_a = parse[3]
        self.fro_b = parse[5]

    def execute(self, full_list : dict[str, Node]) -> tuple[int, int]:
        a = full_list[self.fro_a].execute(full_list)
        b = full_list[self.fro_b].execute(full_list)
        print(f'{self.key}|{self.command}')
        return (a[0] + b[0]) // 2, (a[1] + b[1]) // 2

def create_node(command: str) -> Node:
    if 'between' in command:
        return NodeBetween(command)
    elif 'at' in command:
        return NodeAt(command)
    elif 'from' in command:
        return NodeFrom(command)
    else:
        raise Exception(f"Unknown command: {command}")

nodes = {}
for command in data.split('\n'):
    node = create_node(command)
    nodes[node.key] = node

print(nodes['SHOVEL'].execute(nodes))

# %% Day 7 | Part 1 | Final
from abc import ABC, abstractmethod

data = ''
with open('data/day7', 'r') as file:
    data = file.read().strip()

class Node(ABC):
    def __init__(self, command: str):
        self.command = command
        parse = command.split()
        self.key = parse[0]

    @abstractmethod
    def execute(self, full_list) -> tuple[int, int]:
        pass

    def __str__(self) -> str:
        return f'{self.key}|{self.command}'


class NodeAt(Node):
    def __init__(self, command: str):
        super().__init__(command)
        parse = command.split()
        tu = parse[3].split(',')
        self.loc = (int(tu[0]), int(tu[1]))

    def execute(self, full_list : dict[str, Node]) -> tuple[int, int]:
        print(f'{self.key}|{self.command}')
        return self.loc


class NodeFrom(Node):
    def __init__(self, command: str):
        super().__init__(command)
        parse = command.split()
        tu = parse[2].split(',')
        self.mov = (int(tu[0]), int(tu[1]))
        self.fro = parse[4]


    def execute(self, full_list : dict[str, Node]) -> tuple[int, int]:
        past = full_list[self.fro].execute(full_list)
        print(f'{self.key}|{self.command}')
        return past[0] + self.mov[0], past[1] + self.mov[1]


class NodeBetween(Node):
    def __init__(self, command: str):
        super().__init__(command)
        parse = command.split()
        self.fro_a = parse[3]
        self.fro_b = parse[5]

    def execute(self, full_list : dict[str, Node]) -> tuple[int, int]:
        a = full_list[self.fro_a].execute(full_list)
        b = full_list[self.fro_b].execute(full_list)
        print(f'{self.key}|{self.command}')
        return (a[0] + b[0]) // 2, (a[1] + b[1]) // 2

def create_node(command: str) -> Node:
    if 'between' in command:
        return NodeBetween(command)
    elif 'at' in command:
        return NodeAt(command)
    elif 'from' in command:
        return NodeFrom(command)
    else:
        raise Exception(f"Unknown command: {command}")

nodes = {}
for command in data.split('\n'):
    node = create_node(command)
    nodes[node.key] = node

print(nodes['SHOVEL'].execute(nodes))

# %% Day 7 | Part 2 | test
from abc import ABC, abstractmethod
from PIL import Image, ImageDraw

seen = {}

data = ''
with open('data/day7', 'r') as file:
    data = file.read().strip()

class Node(ABC):
    def __init__(self, command: str):
        self.command = command
        parse = command.split()
        self.key = parse[0]

    @abstractmethod
    def execute(self, full_list) -> tuple[int, int]:
        pass

    @abstractmethod
    def check(self, full_list) -> bool:
        pass

    def __str__(self) -> str:
        return f'{self.key}|{self.command}'


class NodeAt(Node):
    def __init__(self, command: str):
        super().__init__(command)
        parse = command.split()
        tu = parse[3].split(',')
        self.loc = (int(tu[0]), int(tu[1]))

    def execute(self, full_list : dict[str, Node]) -> tuple[int, int]:
        if self.key in seen:
            return seen[self.key]

        seen[self.key] = self.loc
        return seen[self.key]

    def check(self, full_list : dict[str, Node]) -> bool:
        return True


class NodeFrom(Node):
    def __init__(self, command: str):
        super().__init__(command)
        parse = command.split()
        tu = parse[2].split(',')
        self.mov = (int(tu[0]), int(tu[1]))
        self.fro = parse[4]


    def execute(self, full_list : dict[str, list[Node]]) -> tuple[int, int]:
        if self.key in seen:
            return seen[self.key]
        if self.fro in full_list:
            past = []
            for sub in full_list[self.fro]:
                past.append(sub.execute(full_list))

            seen[self.key] = past[0] + self.mov[0], past[1] + self.mov[1]
            return seen[self.key]
        raise ValueError

    def check(self, full_list : dict[str, Node]) -> bool:
        return self.fro in full_list and full_list[self.fro].check(full_list)


class NodeBetween(Node):
    def __init__(self, command: str):
        super().__init__(command)
        parse = command.split()
        self.fro_a = parse[3]
        self.fro_b = parse[5]

    def execute(self, full_list : dict[str, Node]) -> tuple[int, int]:
        if self.key in seen:
            return seen[self.key]
        if self.fro_a in full_list and self.fro_b in full_list:
            a = full_list[self.fro_a].execute(full_list)
            b = full_list[self.fro_b].execute(full_list)

            seen[self.key] = (a[0] + b[0]) // 2, (a[1] + b[1]) // 2
            return seen[self.key]
        raise ValueError

    def check(self, full_list : dict[str, Node]) -> bool:
        return (self.fro_a in full_list and self.fro_b in full_list
                and full_list[self.fro_a].check(full_list) and full_list[self.fro_b].check(full_list))

def create_node(command: str) -> Node:
    if 'between' in command:
        return NodeBetween(command)
    elif 'at' in command:
        return NodeAt(command)
    elif 'from' in command:
        return NodeFrom(command)
    else:
        raise Exception(f"Unknown command: {command}")

nodes = {}
for command in data.split('\n'):
    node = create_node(command)
    if node not in nodes:
        nodes[node] = [node]
    else:
        nodes[node].append(node)
grid = set()

pruned_nodes = {}
for node in nodes:
    if nodes[node].check(nodes):
        pruned_nodes[node] = nodes[node]

for node in pruned_nodes:
    d = pruned_nodes[node].execute(pruned_nodes)
    grid.add(d)

print(nodes['X'])

#img = Image.new("RGB", (edge[0] - zero[0], edge[1] - zero[1]), color="black")
#draw = ImageDraw.Draw(img)
#draw.point(normalize, fill="white")
#img.save("data/day7.png")

#for x in range(edge[0] - zero[0]):
#    for y in range(edge[1] - zero[1]):
#        print(f'{"*" if (x + zero[0], y + zero[1]) in grid else " "}', end='')
#    print()


