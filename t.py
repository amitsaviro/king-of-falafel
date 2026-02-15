class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

def preOrderWord(root, word):
    if not word:
        return True
    if not root:
        return False

    stack = [root]
    i = 0  # index for word

    while stack:
        node = stack.pop()

        if node.val == word[i]:
            i += 1
            if i == len(word):
                return True

        # Push right first so left gets processed first (pre-order: root → left → right)
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)

    return False
# Build the tree
root = TreeNode('T')
root.left = TreeNode('u')
root.right = TreeNode('P')

root.left.left = TreeNode('r')
root.left.right = TreeNode('S')
root.left.right.left = TreeNode('l')
root.left.right.right = TreeNode('a')
root.left.right.right.right = TreeNode('F')

root.right.right = TreeNode('A')
root.right.right.right = TreeNode('H')
print(preOrderWord(root, "SaF"))   # ✅ True  → יש S, אחריו a, אחריו F
print(preOrderWord(root, "SAE"))   # ❌ False → אין E
print(preOrderWord(root, "TuP"))   # ✅ True
print(preOrderWord(root, "TPH"))   # ✅ True
print(preOrderWord(root, "TARF"))  # ❌ False
