#kruskal algorithm:

# need to pick nodes that form the mst
# for that how to approach, pick the min edges and make sure that the prev vis nodes are not visited
# if the previously visited node is picked up this will form a cycle
# can check if cycle is forming using dsu.

from dsu import DSU

def kruskals(edge_list: list[tuple[int]]):
    # need to sort the edge list firstly to pick the min edges always
    edge_list.sort(key=lambda x: x[2]) # (u, v, cost)

    dsu = DSU()
    total_cost = 0
    # edges = 0

    for edge in edge_list:
        node1 = edge[0]
        node2 = edge[1]
        cost = edge[2]

        # need to check if picking this edge will not create any cycle
        if dsu.find_parent(node1) != dsu.find_parent(node2):
            # can pick this edge
            dsu.union_by_size(node1, node2)
            total_cost += cost
            edges += 1

        
        """
            an optimization can be put here:
                
            if have total number of nodes then can create a dsu object(not required though) with total nodes(will work without this as well)
            can put a condition:
                if edges == total_nodes - 1:
                    # mst is ready
                    break
        """

    return total_cost


if __name__ == "__main__":
    edges = [
        # Component A
        (2, 0, 1), 
        (3, 1, 2), 
        (6, 0, 2),
        
        # Component B
        (4, 3, 4), 
        (5, 4, 5),
        
        # Component C (Node 6)
        # No edges exist for node 6, so it won't appear in this list
    ]
    print(f"total cost to build mst: {kruskals(edges)}")

