from TreeNode import TreeNode
from collections import deque

def zigzag(root: TreeNode):
    # like inorder only but need to maintain a flag to know to put left or right child first followed by another child
    # but this needs to be done per level, not per popping, so require a nested loop to put all the nodes in a same fashion for an entire level
    # so need to know the size at each level, that will know since previously already emptied the previous level, only the current level would be there
    # but if inserting the left node first in the queue will get the firs node afterwards, so how to get the children of the right node first, not possible using queue
    # so need a list that will store all the nodes of a level and will reverse it based on the flag
    # will always put left child first and then right child
    flag = 1 # left and then right
    queue = deque()
    queue.append(root)

    while queue: 
        size_of_cur_level = len(queue)
        elements = []

        while size_of_cur_level:
            node = queue.popleft()

            elements.append(node.val)

            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)


            size_of_cur_level -= 1
            
        # now how to get the elments, in the reverse order(right to left) or left to right
        if flag:
            # get in the reverse order
            elements.reverse()
            print(elements)
        else:
            print(elements)

        flag = 1 - flag
    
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

    print("Zigzag Traversal:")
    zigzag(root)
