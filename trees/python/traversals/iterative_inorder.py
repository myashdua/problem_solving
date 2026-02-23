# left root right

from TreeNode import TreeNode

def iterative_inorder(root: TreeNode):
    """
        lets say using a stack, since need left first, pushed the node and all of its left children.
        start popping, as soon as popped, check if right there and then push that.

        but now how to push all the left items of the right node?
        
        its better when pushing a node push all its left branch as well
    """
    stack = []

    node = root
    while node:
        stack.append(node)
        node = node.left

    while stack:
        node = stack.pop()

        print(node.val)

        if node.right:
            temp = node.right
            while temp:
                stack.append(temp)
                temp = temp.left


def better_iterative_inorder(root: TreeNode):
    """
        think about what is done in recursion and how auxilary stack handles that.
        - Push the left until reaches None
        - When reached None this is when  it prints the node and moves to right
        - When reach the right node, moves to left again, this is what is done from the first step so basically push the right node and repeat

        this basically does what the above function did
    """

    stack = []
    node = root

    while True:
       # need to push until encounters None first
        if node:
            stack.append(node)
            node = node.left
        else:
            # need to check first if the stack is empty
            if len(stack) == 0:
                break # traversal complete
            
            # pop 
            node = stack.pop()
            print(node.val)
            # now need to do the same with right what done with root node
            node = node.right

    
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

    print("iterative inorder Traversal:")
    better_iterative_inorder(root)
