class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Codec:
    def serialize(self, root: TreeNode | None) -> str:
        res = []

        def dfs(node: TreeNode | None):
            # 1. If node is None, append "None" and return
            if not node:
                res.append("None")
                return
            
            # 2. Append str(node.val), then recurse left and right
            res.append(str(node.val))
            
            dfs(node.left)
            dfs(node.right)


        dfs(root)
        return ",".join(res)

    def deserialize(self, data: str) -> TreeNode | None:
        vals = data.split(",")
        i = 0

        def dfs() -> TreeNode | None:
            nonlocal i
            # 1. If vals[i] == "None", increment i and return None
            if vals[i] == "None":
                i += 1
                return None
            
            # 2. Create TreeNode(int(vals[i])), increment i
            node = TreeNode(int(vals[i]))
            i += 1

            # 3. Assign node.left = dfs() and node.right = dfs()
            node.left = dfs()
            node.right = dfs()
            
            # 4. Return node
            return node

        return dfs()