from TreeNode import TreeNode
from collections import deque

def level_order(root: TreeNode):
    if root is None:
        return
    q = deque()
    q.append(root)

    while q:
        node = q.popleft()

        print(f"{node.val}")

        # need to put all the children of this node in the queue
        if node.left:
            q.append(node.left)
        if node.right:
            q.append(node.right)
            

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

    print("level order Traversal:")
    level_order(root)
