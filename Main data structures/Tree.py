


class TreeNode():
    def __init__(self, value):
        self.value = value
        self.children = []

def add_child(parent, child_value):
    child_node = TreeNode(child_value)
    parent.children.append(child_node)

def remove_child(parent, child_value):
    parent.children = [child for child in parent.children if child.value != child_value]

def print_tree(node, level=0):
    print("  " * level + str(node.value))
    for child in node.children:
        print_tree(child, level + 1)

def breadth_first_search(root, value):
    queue = [root]

    while queue:
        current_node = queue.pop(0)

        if current_node.value == value:
            return current_node

        queue.extend(current_node.children)

    return None

def depth_first_search(node, value):
    if node.value == value:
        return node

    for child in node.children:
        result = depth_first_search(child, value)
        if result is not None:
            return result

    return None
# main

root = TreeNode("Root")
add_child(root, "Child 1")
add_child(root, "Child 2")
add_child(root.children[0], "Grandchild 1")
add_child(root.children[0], "Grandchild 2")

print_tree(root)
    
node = breadth_first_search(root, "Grandchild 2")
if node is not None:
    print(f"Node found: {node.value}")
else:
    print("Node not found")

remove_child(root, "Child 1")
print_tree(root)