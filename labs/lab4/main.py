from collections import deque

tree = {
    "Предприятие": ["Производство", "Снабжение", "Финансы"],
    "Производство": ["Цех №1", "Цех №2"],
    "Цех №1": ["Участок сборки"],
    "Снабжение": ["Склад сырья"],
    "Финансы": ["Бухгалтерия"],
    "Цех №2": [],
    "Участок сборки": [],
    "Склад сырья": [],
    "Бухгалтерия": []
}

def get_leaves(tree, node):
    leaves = []
    if tree[node] == []:
        return [node]
    for child in tree[node]:
        leaves.extend(get_leaves(tree, child))
    return leaves


def tree_height(tree, node):
    if tree[node] == []:
        return 0
    heights = []
    for child in tree[node]:
        heights.append(tree_height(tree, child))
    return 1 + max(heights)


def find_path(tree, cur, find):
    if cur == find:
        return [cur]
    for child in tree[cur]:
        path = find_path(tree, child, find)
        if path is not None:
            return [cur] + path
    return None

print(find_path(tree, "Предприятие", "Участок сборки"))




class BSTNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

class BST:
    def __init__(self):
        self.root = None

    def insert(self, value):
        if self.root is None:
            self.root = BSTNode(value)
            return
        cur = self.root
        while True:
            if value < cur.value:
                if cur.left is None:
                    cur.left = BSTNode(value)
                    return
                cur = cur.left
            elif value > cur.value:
                if cur.right is None:
                    cur.right = BSTNode(value)
                    return
                cur = cur.right
            else:
                return

    def search(self, value):
        cur = self.root
        visited = []
        while cur is not None:
            visited.append(cur.value)
            if cur.value == value:
                return cur, visited
            elif value < cur.value:
                cur = cur.left
            else:
                cur = cur.right

        return None, visited

    def height(self, node=None):
        if self.root is None:
            return -1
        if node is None:
            node = self.root
        left_height = -1
        right_height = -1
        if node.left is not None:
            left_height = self.height(node.left)
        if node.right is not None:
            right_height = self.height(node.right)

        return 1 + max(left_height, right_height)


values = [40, 20, 60, 10, 30, 50, 70, 25]

bst = BST()

for value in values:
    bst.insert(values)

result, visited = bst.search(25)
print(result, visited)

result, visited = bst.search(55)
print(result, visited)
print(bst.height())


sorted_bst = BST()
for values in sorted(values):
    sorted_bst.insert(values)
print(sorted_bst.height())



vertices = ["A", "B", "C", "D", "E", "F", "G"]
edges = [
    ("A", "B"), ("A", "C"),
    ("B", "D"), ("B", "E"),
    ("C", "E"), ("D", "F"),
    ("E", "F"), ("D", "B")
]


graph = {}
for vertex in vertices:
    graph[vertex] = []

for start, end in edges:
    graph[start].append(end)


for vertex in graph:
    print(vertex, graph[vertex])


matrix = []
for vertex in vertices:
    row = []
    for neighbor in vertices:
        if neighbor in graph[vertex]:
            row.append(1)
        else:
            row.append(0)
    matrix.append(row)

print("  ", vertices)
for i in range(len(vertices)):
    print(vertices[i], matrix[i])




def is_isolated_vertex(main_vertex):
    incoming = 0
    for vertex in graph:
        if main_vertex in graph[vertex]:
            incoming += 1
    outgoing = len(graph[main_vertex])
    return [incoming, outgoing]
print(is_isolated_vertex('B'))

isolated_vertex = []
for vertex in vertices:
    if is_isolated_vertex(vertex) == [0, 0]:
        isolated_vertex.append(vertex)
print(isolated_vertex)


def has_cycle(graph, node, visited, active):
    visited.add(node)
    active.add(node)
    for neighbor in graph[node]:
        if neighbor not in visited:
            if has_cycle(graph, neighbor, visited, active):
                return True
        elif neighbor in active:
            return True
    active.remove(node)
    return False


visited = set()
active = set()
cycle_exists = False

for vertex in graph:
    if vertex not in visited:
        if has_cycle(graph, vertex, visited, active):
            cycle_exists = True
            break
print("Есть ли цикл:", cycle_exists)
print("B->D->B")


def shortest_path(graph, start, end):
    queue = deque([[start]])
    visited = {start}
    while queue:
        path = queue.popleft()
        cur = path[-1]
        if cur == end:
            return path
        for neighbor in graph[cur]:
            if neighbor not in visited:
                visited.add(neighbor)
                new_path = path + [neighbor]
                queue.append(new_path)
    return None


path = shortest_path(graph, "A", "F")
print("Путь от A до F:", path)
print("Количество переходов:", len(path) - 1)
print("Путь от A до G:", shortest_path(graph, "A", "G"))
print("Путь от F до A:", shortest_path(graph, "F", "A"))
