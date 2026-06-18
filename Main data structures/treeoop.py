
class Node():
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

    def add(self, data):
        if data < self.data:
            if self.left is None:
                self.left = Node(data)
            else:
                self.left.add(data)
        else:
            if self.right is None:
                self.right = Node(data)
            else:
                self.right.add(data)

    
class Tree():
    def __init__(self):
        self.root = None
    
    def add(self, data):
        if self.root is None:
            self.root = Node(data)
        else:
            self.root.add(data)

