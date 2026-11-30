class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def buildTree(preorder: list[int], inorder: list[int]) -> TreeNode | None:
    idx_map = {val: i for i, val in enumerate(inorder)}
    pre_idx = 0

    def helper(left: int, right: int) -> TreeNode | None:
        nonlocal pre_idx
        # 1. Base case: if left > right, this subtree is empty -> return None
        if left > right:
            return None

        # 2. Pick root_val = preorder[pre_idx], increment pre_idx, create TreeNode(root_val)
        root_val = preorder[pre_idx]
        pre_idx += 1
        root = TreeNode(root_val)

        # 3. Look up mid = idx_map[root_val]
        mid = idx_map[root_val]

        # 4. Build root.left (left to mid - 1) and root.right (mid + 1 to right)
        #    (Order matters here! Why must root.left be built before root.right?)
        root.left = helper(left, mid - 1)
        root.right = helper(mid + 1, right)

        # 5. Return root
        return root

    return helper(0, len(inorder) - 1)

# ---------- test helper ----------

def treeToList(root):
    # Turns a tree into a level-order list, like LeetCode shows it, so it's easy to print and compare.
    if not root:
        return []
    result = []
    queue = [root]
    while queue:
        node = queue.pop(0)
        if node:
            result.append(node.val)
            queue.append(node.left)
            queue.append(node.right)
        else:
            result.append(None)
    while result and result[-1] is None:   # drop trailing Nones
        result.pop()
    return result


# ---------- test cases: (preorder, inorder, expected tree as a level-order list) ----------
# In the expected lists, None means "no node here", e.g. [1, None, 2] is 1 with only a right child 2.

tests = [
    ([3, 9, 20, 15, 7], [9, 3, 15, 20, 7], [3, 9, 20, None, None, 15, 7]),  # LeetCode example 1
    ([-1], [-1], [-1]),                                                     # LeetCode example 2: single node
    ([1, 2], [2, 1], [1, 2]),                                               # only a left child
    ([1, 2], [1, 2], [1, None, 2]),                                         # only a right child
    ([1, 2, 3], [2, 1, 3], [1, 2, 3]),                                      # root with two children
    ([1, 2, 4, 5, 3, 6, 7], [4, 2, 5, 1, 6, 3, 7], [1, 2, 3, 4, 5, 6, 7]),  # full tree
    ([1, 2, 3, 4], [4, 3, 2, 1], [1, 2, None, 3, None, 4]),                 # every node only has a left child
    ([1, 2, 3], [1, 2, 3], [1, None, 2, None, 3]),                          # every node only has a right child
    ([3, 1, 2, 4], [1, 2, 3, 4], [3, 1, 4, None, 2]),                       # uneven tree
]

for preorder, inorder, expected in tests:
    got = treeToList(buildTree(preorder, inorder))
    status = "PASS" if got == expected else "FAIL"
    print(f"{status}  preorder={preorder}  inorder={inorder}  got={got}  expected={expected}")
