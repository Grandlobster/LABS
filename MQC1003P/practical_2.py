
class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1         
 
def bst_insert(root, key):
    """Insert key into the BST rooted at root and return the root."""
    if root is None:
        return Node(key)
    if key < root.key:
        root.left = bst_insert(root.left, key)
    elif key > root.key:
        root.right = bst_insert(root.right, key)
    return root                
 
def height(n):
    return n.height if n else 0
 
def balance(n):
    return height(n.left) - height(n.right) if n else 0
 
def update(n):
    n.height = 1 + max(height(n.left), height(n.right))
 
def right_rotate(y):
    x = y.left
    y.left = x.right
    x.right = y
    update(y)
    update(x)
    return x
 
def left_rotate(x):
    y = x.right
    x.right = y.left
    y.left = x
    update(x)
    update(y)
    return y
 
def avl_insert(root, key):
    if root is None:
        return Node(key)
    if key < root.key:
        root.left = avl_insert(root.left, key)
    elif key > root.key:
        root.right = avl_insert(root.right, key)
    else:
        return root
    update(root)
    bf = balance(root)
    if bf > 1 and key < root.left.key:          
        print(f"  LL imbalance at {root.key}: right rotation")
        return right_rotate(root)
    if bf < -1 and key > root.right.key:       
        print(f"  RR imbalance at {root.key}: left rotation")
        return left_rotate(root)
  
    if bf > 1 and key > root.left.key:        
        print(f"  LR imbalance at {root.key}: left-right rotation")
        root.left = left_rotate(root.left)
        return right_rotate(root)
    if bf < -1 and key < root.right.key:       
        print(f"  RL imbalance at {root.key}: right-left rotation")
        root.right = right_rotate(root.right)
        return left_rotate(root)
    return root
 

def inorder(n):
    return inorder(n.left) + [n.key] + inorder(n.right) if n else []
 
def preorder(n):
    return [n.key] + preorder(n.left) + preorder(n.right) if n else []
 
def tree_height(n):
    return 0 if n is None else 1 + max(tree_height(n.left), tree_height(n.right))
 
keys = [10, 20, 30, 40, 50, 25]
print("Keys inserted in order:", keys)
 
print("\n(i) BINARY SEARCH TREE")
bst = None
for k in keys:
    bst = bst_insert(bst, k)
print("  Inorder  :", inorder(bst))
print("  Preorder :", preorder(bst))
print("  Root     :", bst.key, "| Height:", tree_height(bst))
 
print("\n(ii) AVL TREE")
avl = None
for k in keys:
    avl = avl_insert(avl, k)
print("  Inorder  :", inorder(avl))
print("  Preorder :", preorder(avl))
print("  Root     :", avl.key, "| Height:", tree_height(avl))
