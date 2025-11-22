# editor.py
class Node:
    def __init__(self, ch):
        self.char = ch
        self.prev = None
        self.next = None

class TextEditor:
    def __init__(self):
        self.head = Node(None)  # dummy head
        self.cursor = self.head
        self.tail = self.head

    def insert(self, ch):
        new = Node(ch)
        new.prev = self.cursor
        new.next = self.cursor.next
        if self.cursor.next:
            self.cursor.next.prev = new
        else:
            self.tail = new
        self.cursor.next = new
        self.cursor = new

    def delete(self):
        if self.cursor == self.head:
            return
        to_del = self.cursor
        self.cursor = self.cursor.prev
        self.cursor.next = to_del.next
        if to_del.next:
            to_del.next.prev = self.cursor
        else:
            self.tail = self.cursor

    def move_left(self):
        if self.cursor != self.head:
            self.cursor = self.cursor.prev

    def move_right(self):
        if self.cursor.next:
            self.cursor = self.cursor.next

    def get_text(self):
        out = []
        node = self.head.next
        while node:
            out.append(node.char)
            node = node.next
        return ''.join(out)
