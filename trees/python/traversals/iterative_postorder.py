# left right root (reverse this: root right left)

from TreeNode import TreeNode


def iterative_postorder(root):
    """
        WRONG:
        ------
        since don't need to pring the root node first, will have the access to the lst later
        - will move till the right first
        - then when reach the leaf node, basically when cannot move right will print it and move back
        - will get a node, now cannot print it since need the left subtree first, so how to know that cannot print this, this is a problem
        - This wasn't a problem in inorder as root was in between to print

        Correct approach:
        -----------------
        left right root (reverse this: root right left)

        Now think of doing the reverse with stack:
        - put the root in the stack
        - pop it put its left child and then right child
        - Now since will get the right first do the above process till the stack is empty

        Since need to reverse this output, when popping put it into another stack and then finally empty this

        Note: couldn't understand how to do this with single stack yet so not doing that as of now.
    """

    stack = []
    res_stack = []
    stack.append(root)
    while stack:
        node = stack.pop()

        # putting this into another stack
        res_stack.append(node)

        if node.left:
            stack.append(node.left)
        if node.right:
            stack.append(node.right)

    # getting the ans finally
    while res_stack:
        print(res_stack.pop().val)
    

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

    print("iterative postorder Traversal:")
    iterative_postorder(root)
