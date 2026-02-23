from TreeNode import TreeNode

def vertical_order(node, vertical, level, res):
    """
        will store the vertical order like -2 -1 0 1.. in  map
        also for each vertical order, if there are multiple nodes in a level, they need to be sorted, so nodes at each level can be placed in a list(cannot use set as values could be same as well)
        doing an inorder travesal
    """
    if node is None:
        return
    
    if vertical not in res:
        res[vertical] = dict()
    if level not in res[vertical]:
        res[vertical][level] = []

    res[vertical][level].append(node.val)

    vertical_order(node.left, vertical-1, level+1, res)
    vertical_order(node.right, vertical+1, level+1, res)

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
    res = dict()

    vertical_order(root, 0, 0, res)
    
    # now need to get all the values
    # sorting the dict based on verticals first, since the insertion order is maintained no neecd to sort the internal dictionary of levels

    """
    # sorted_res = dict(sorted(res.items()))
    # # now need to sort each list 
    # for vertical in sorted_res:
    #     for level in sorted_res[vertical]:
    #         sorted_res[vertical][level].sort()

    # now need to combine all the levels into a single list
    # final_res = []
    # for vertical in sorted_res:
    #     vertical_nodes = []
    #     for level in sorted_res[vertical]:
    #         # reading the list
    #         for element in sorted_res[vertical][level]:
    #             vertical_nodes.append(element)
    #     final_res.append(vertical_nodes)
    """

    # all of the above multilie comment can be done in a single line using list comprehension
    final_res = [[node for level in res[vertical] for node in sorted(res[vertical][level])] for vertical in sorted(res)] 
        
    print(f"final result: {final_res}")

