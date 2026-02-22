# DSU is a data structure that basically supports 2 operations:
    # finding the ultimate parent of a node
    # union of two disjoint sets(think of it like union of 2 trees/graphs/nodes), thus changing the parent and rank or size fo the overall ultimate parent node.

# what DSU helps in:
    # basically telling if 2 nodes are connected, if they are, they must be sharing an ultimate parent
    # detecting cycles

# so whenever connectivity is something that needs to be checked so assuming frequent changes in the graph or lets say dynamic graphs, this data structure can be used

from collections import defaultdict

class DSU:
    """
        there is path compression used as all the nodes parent is root node itself.
        So if used rank or union by rank instead of size, rank doesn't provide the correct picture of the height of the tree.
        So instead used size and union by size
        This can provide info like how many nodes are there in a component and updates itself if 2 components are joined together
    """

    def __init__(self): # can pass total number of nodes and initialize self.parent = list(range(total_node))
        self.parent = {}
        self.size = defaultdict(lambda: 1)

    def find_parent(self, node):
        # base case(if not in self.parent: if node's parent is node itself)
        if node not in self.parent:
            self.parent[node] = node
            return node
        # need this base case if already have assigned a node as its own parent and then joining another node to this root node
        if self.parent[node] == node:
            return node
        
        # rec case
        self.parent[node] = self.find_parent(self.parent[node])
        return self.parent[node]

    def union_by_size(self, node1, node2):
        # need to get the root of the sets or say the ultimate parent of the set to do union
        parent1 = self.find_parent(node1)
        parent2 = self.find_parent(node2)

        if parent1 == parent2:
            return
        
        if self.size[parent1] <= self.size[parent2]:
            # joining parent1 to parent2
            self.parent[parent1] = parent2
            self.size[parent2] += self.size[parent1]
        else:
            self.parent[parent2] = parent1
            self.size[parent1] += self.size[parent2]