from TreeNode import TreeNode

def boundary_traversal(root):
    """
        - Get all the nodes in the left, if no left at some level, go right
        - Get all the leaf nodes
        - Get all the nodes in the right, if no right at some level, go left

        can't do something like left root right(inorder) because it will take every node, only want the boundary ones
    
    """
    if root is None:
        return []
    
    if root.left is None and root.right is None:
        return [root.val]
    
    res = []

    def get_leaf_nodes(node):
        # need to get all the leaf nodes as these would always be present in the boundary
        # inorder traversal will do since need from left to right
        if node is None:
            return
        if(node.left is None and node.right is None):
            res.append(node.val)
            return
        get_leaf_nodes(node.left)
        get_leaf_nodes(node.right)

    def get_left_boundary(node):
        # need to go to left, if no left need to go to right, so either left node or right node
        # also as soon as reach the leaf nodes, need to stop
        if node.left is None and node.right is None:
            return
        
        res.append(node.val)

        if node.left:
            get_left_boundary(node.left)
        else:
            get_left_boundary(node.right)
        

    def get_right_boundary(node, right_boudary):
        if node.left is None and node.right is None:
            return
        
        right_boudary.append(node.val)

        if node.right:
            get_right_boundary(node.right, right_boudary)
        else:
            get_right_boundary(node.left, right_boudary)
        return right_boudary

    res.append(root.val)
    if root.left:
        get_left_boundary(root.left)
    get_leaf_nodes(root)
    if root.right:
        right_boundary = []
        res = res + list(reversed(get_right_boundary(root.right, right_boundary)))
    return res
    

if __name__ == "__main__":
    # Tree Structure:
    #                 100
    #                  |
    #                 150
    #                /   \
    #              75     125
    #             / \     /  \
    #           75  ( ) ( )   190
    #          / \           /   \
    #         60 ( )        ( )  190
    #        /  \               /   \
    #      25    110          160   175
    #     /  \   /  \        /  \   /  \
    #    85  95 90  90     110 180 200 200
    #          /  \ /  \
    #        95  130 145 140

    # Level 0 & 1
    root = TreeNode(100)
    root.left = TreeNode(150) # Root behaves as a single path initially 

    # Level 2
    root.left.left = TreeNode(75)
    root.left.right = TreeNode(125)

    # Level 3
    root.left.left.left = TreeNode(75)
    root.left.right.right = TreeNode(190)

    # Level 4
    root.left.left.left.left = TreeNode(60)
    root.left.right.right.right = TreeNode(190)

    # Level 5
    root.left.left.left.left.left = TreeNode(25)
    root.left.left.left.left.right = TreeNode(110)
    root.left.right.right.right.left = TreeNode(160)
    root.left.right.right.right.right = TreeNode(175)

    # Level 6 (Leaf Nodes)
    root.left.left.left.left.left.left = TreeNode(85)
    root.left.left.left.left.left.right = TreeNode(95)
    
    root.left.left.left.left.right.left = TreeNode(90)
    root.left.left.left.left.right.right = TreeNode(90)
    
    root.left.right.right.right.left.left = TreeNode(110)
    root.left.right.right.right.left.right = TreeNode(180)
    
    root.left.right.right.right.right.left = TreeNode(200)
    root.left.right.right.right.right.right = TreeNode(200)

    # Level 7 (Deepest Central Leaves)
    root.left.left.left.left.right.left.left = TreeNode(95)
    root.left.left.left.left.right.left.right = TreeNode(130)
    root.left.left.left.left.right.right.left = TreeNode(145)
    root.left.left.left.left.right.right.right = TreeNode(140)

    print("Boundary Travesal: ")
    print(boundary_traversal(root.left)) 