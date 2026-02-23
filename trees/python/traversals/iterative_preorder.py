#  root left right

from TreeNode import TreeNode


def  iterative_preorder(root: TreeNode):
    """
        since need the whole left branch first, when ever pushing any node, will push every left child along with it till get None
        After that when popping a node, if the right child exist, will push the right child and since pushing a node, need to follow the above statement

        WRONG: the above approach is totally wrong:
            - firstly need to push the whole left branch in the queue
            - when take out the root will push its right child
            - but in the lower left subtree, need the root's right children first than the tree's root's right children
        
        Correct approach
        -----------------

        using stack, since last in first out, and need left first so will put right child first and then the left child
        push the node
        when taking out the node, push its right child first and then the left child
        since lifo, as get the left first, will push its right and then left, so this is last will continue in the left subtree only
    """
    if root is None:
        return
    stack = []
    stack.append(root)

    while stack:
        node = stack.pop()
        # push right and left child
        print(node.val)

        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)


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

    print("iterative preorder Traversal:")
    iterative_preorder(root)
