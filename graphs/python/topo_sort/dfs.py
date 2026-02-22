# a->b->c

# when a dfs is done from a node, this means all the nodes that are visited afterwards are dependent on this node
# so this node needs to be visited first
# if there are multiple dependencies for the nbr of this node, the nbr will be approached again by other node but since already visited will not be visited again
# and then this other node will be put in the array from the front
# so the dependencies are met first and then all the nbrs

from collections import deque

def dfs(adj_list, node, topo_ordering: deque[int], vis):
    vis.add(node)

    for nbr in adj_list[node]:
        if nbr not in vis: 
            dfs(adj_list, nbr, topo_ordering, vis)

    # all the nbrs are visited, this means all the nodes that somehow depend on this node are visited, but this node needs to be visited before them in topo sort
    topo_ordering.appendleft(node)


if __name__ == "__main__":
    # A Directed Acyclic Graph (DAG)
    adj_list = {
        5: [2, 0],
        4: [0, 1],
        2: [3],
        3: [1],
        0: [],
        1: [],
        6: [7],
        7: [8],
        8: [],
        9: [8]
    }
    vis = set()
    topo_ordering = deque()

    for node in adj_list:
        if node not in vis:
            dfs(adj_list, node, topo_ordering, vis)

    for node in topo_ordering:
        print(f"{node}")