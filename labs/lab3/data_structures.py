class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def append(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self.size += 1

    def to_list_recursive(self, node=None, first_call=True):
        if first_call:
            node = self.head
        if node is None:
            return []
        return [node.value] + self.to_list_recursive(node.next, False)

    def find_recursive(self, isbn, node=None, first_call=True):
        if first_call:
            node = self.head
        if node is None:
            return None
        if node.value["isbn"] == isbn:
            return node.value
        return self.find_recursive(isbn, node.next, False)

    def reverse(self):
        prev = None
        cur = self.head
        self.tail = self.head
        while cur is not None:
            next_node = cur.next
            cur.next = prev
            prev = cur
            cur = next_node
        self.head = prev

    def __len__(self):
        return self.size

    def __repr__(self):
        return f"LinkedList({self.to_list_recursive()!r})"




class Stack:
    def __init__(self):
        self.top = None
        self.size = 0

    def push(self, value):
        new_node = Node(value)
        new_node.next = self.top
        self.top = new_node
        self.size += 1

    def pop(self):
        if self.top is None:
            raise IndexError("стек пуст")
        value = self.top.value
        self.top = self.top.next
        self.size -= 1
        return value

    def remove_value(self, value):
        prev = None
        cur = self.top
        while cur is not None:
            if cur.value == value:
                if prev is None:
                    self.top = cur.next
                else:
                    prev.next = cur.next
                self.size -= 1
                return True
            prev = cur
            cur = cur.next
        return False

    def contains(self, value):
        cur = self.top
        while cur is not None:
            if cur.value == value:
                return True
            cur = cur.next
        return False

    def __repr__(self):
        values = []
        cur = self.top
        while cur is not None:
            values.append(cur.value)
            cur = cur.next
        return f"Stack(top_to_bottom={values!r})"


class Queue:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def enqueue(self, value):
        new_node = Node(value)
        if self.tail is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self.size += 1

    def dequeue(self):
        if self.head is None:
            raise IndexError("очередь пуста")
        value = self.head.value
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        self.size -= 1
        return value

    def to_list(self):
        values = []
        cur = self.head
        while cur is not None:
            values.append(cur.value)
            cur = cur.next
        return values

    def __len__(self):
        return self.size

    def __repr__(self):
        return f"Queue({self.to_list()!r})"


class HashTable:
    def __init__(self):
        self.data = {}

    def set(self, key, value):
        self.data[key] = value

    def get(self, key):
        return self.data.get(key)

    def __len__(self):
        return len(self.data)

    def __repr__(self):
        return f"HashTable({self.data!r})"
