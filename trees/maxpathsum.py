class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def maxPathSum(root: TreeNode | None) -> int:
    max_sum = float("-inf")

    def dfs(node: TreeNode | None) -> int:
        nonlocal max_sum
        # 1. Base case
        if not node:
            return 0

        # 2. Get left_gain and right_gain (clamped at 0 so we drop negative paths)
        left = max(dfs(node.left), 0)
        right = max(dfs(node.right), 0)

        # 3. Job 1: Update max_sum with the split path through this node
        max_sum = max(max_sum, node.val + left + right)   

        # 4. Job 2: Return the best single-branch sum to the parent
        return node.val + max(left, right)

    dfs(root)
    return max_sum

def buildTree(values):
    # Builds a tree from a level-order list, like LeetCode shows it.
    # None means "no node here", e.g. [1, None, 2] is 1 with only a right child 2.
    if not values:
        return None
    root = TreeNode(values[0])
    queue = [root]
    i = 1
    while queue and i < len(values):
        node = queue.pop(0)
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1
    return root


# ---------- test cases: (input, expected max path sum) ----------
# A path is any chain of connected nodes (each used once); it doesn't have to pass through the root.

tests = [
    ([1, 2, 3], 6),                                           # LeetCode example 1: 2 -> 1 -> 3
    ([-10, 9, 20, None, None, 15, 7], 42),                    # LeetCode example 2: 15 -> 20 -> 7, skips the root
    ([-3], -3),                                               # single negative node
    ([2, -1], 2),                                             # drop the negative child
    ([-2, -1], -1),                                           # all negative: best is the single biggest node
    ([-1, -2, -3], -1),                                       # all negative, the root is the biggest
    ([1, -2, 3], 4),                                          # 1 -> 3, skip the -2 branch
    ([0, 0, 0], 0),                                           # all zeros
    ([1, 2, None, 3, None, 4], 10),                           # straight chain down the left: 4 -> 3 -> 2 -> 1
    ([5, -1, None, 10], 14),                                  # worth crossing a negative node: 5 -> -1 -> 10
    ([5, 4, 8, 11, None, 13, 4, 7, 2, None, None, None, 1], 48),  # 7 -> 11 -> 4 -> 5 -> 8 -> 13
    ([10, 2, 10, 20, 1, None, -25, None, None, None, None, 3, 4], 42),  # 20 -> 2 -> 10 -> 10
    ([1, -2, -3, 1, 3, -2, None, -1], 3),                     # best is a lone leaf deep in the tree
]

for values, expected in tests:
    got = maxPathSum(buildTree(values))
    status = "PASS" if got == expected else "FAIL"
    print(f"{status}  input={values}  got={got}  expected={expected}")
