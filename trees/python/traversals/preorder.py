from TreeNode import TreeNode

# root left right
def preorder(root: TreeNode):
    # base case
    if root is None:
        return
    
    # rec case, visit the left node first then cur node then the right node
    print(root.val)
    preorder(root.left)
    preorder(root.right)


if __name__ == "__main__":
    # tree:
    #          10
    #        /    \
    #       5      15
    #      / \    /  \
    #     2   7  12   20

    root = TreeNode(10)
    
    # Left Subtree
    root.left = TreeNode(5)
    root.left.left = TreeNode(2)
    root.left.right = TreeNode(7)
    
    # Right Subtree
    root.right = TreeNode(15)
    root.right.left = TreeNode(12)
    root.right.right = TreeNode(20)

    print("Preorder Traversal:")
    preorder(root)
