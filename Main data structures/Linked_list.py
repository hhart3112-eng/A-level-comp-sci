class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    # -----------------------------
    # INSERT METHODS
    # -----------------------------

    def insert_at_head(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insert_at_tail(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        current = self.head
        while current.next:
            current = current.next

        current.next = new_node

    def insert_at_index(self, index, data):

        if index == 0:
            self.insert_at_head(data)
            return

        new_node = Node(data)
        current = self.head
        count = 0

        while current and count < index - 1:
            current = current.next
            count += 1

        if current is None:
            raise IndexError("Index out of range")

        new_node.next = current.next
        current.next = new_node

    # -----------------------------
    # DELETE METHODS
    # -----------------------------

    def delete(self, value):
        if self.head is None:
            return

        if self.head.data == value:
            self.head = self.head.next
            return

        current = self.head
        while current.next and current.next.data != value:
            current = current.next

        if current.next:
            current.next = current.next.next

    def delete_at_index(self, index):
        if index < 0:
            raise IndexError("Index cannot be negative")

        if self.head is None:
            raise IndexError("List is empty")

        if index == 0:
            self.head = self.head.next
            return

        current = self.head
        count = 0

        while current.next and count < index - 1:
            current = current.next
            count += 1

        if current.next is None:
            raise IndexError("Index out of range")

        current.next = current.next.next

    # -----------------------------
    # SEARCH
    # -----------------------------

    def search(self, value):
        current = self.head
        index = 0

        while current:
            if current.data == value:
                return index
            current = current.next
            index += 1

        return -1  # Not found

    # -----------------------------
    # REVERSE METHODS
    # -----------------------------

    def reverse_iterative(self):
        prev = None
        current = self.head

        while current:
            nxt = current.next
            current.next = prev
            prev = current
            current = nxt

        self.head = prev

    def reverse_recursive(self):

        def _reverse(node, prev=None):
            if node is None:
                return prev
            nxt = node.next
            node.next = prev
            return _reverse(nxt, node)

        self.head = _reverse(self.head)

    # -----------------------------
    # DISPLAY
    # -----------------------------

    def display(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")


# -----------------------------
# EXAMPLE USAGE
# -----------------------------

if __name__ == "__main__":
    ll = LinkedList()

    ll.insert_at_head(3)
    ll.insert_at_head(2)
    ll.insert_at_head(1)

    ll.insert_at_tail(4)
    ll.insert_at_tail(5)

    ll.display()

    print("Index of 4:", ll.search(4))

    ll.insert_at_index(2, 99)
    ll.display()

    ll.delete(99)
    ll.display()

    ll.reverse_iterative()
    ll.display()

    ll.reverse_recursive()
    ll.display()
