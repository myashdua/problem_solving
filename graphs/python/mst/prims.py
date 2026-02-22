# prims algorithm basically tries to cover all the nodes of a graph with min cost possible to traverse all
# the algorithm is as follows

# pick the src node
# now pick the edge with min cost. make sure the node being picked is not picked before bcz this defeat the whole purpose of mst
# this also guarantees that node being picked right now cannot be reached from any other path with lower cost since all the other edges have higher cost in this component and same logic will be applied henceforth as well
# continue till all the nodes have been picked
# will be using priority queue to get min cost edge

from queue import PriorityQueue

def prims(adj_list: dict[int, list[tuple[int]]], node, vis):
    pq = PriorityQueue()
    pq.put((0, node))
    total_cost = 0

    # cannot put node in vis here as in normal bfs because then need to put in while putting nbr in pq which cannot be done because not picking all the nbrs edges only the one with min cost
    # so node will be put in vis once the edge is confirmed to be used in mst

    while not pq.empty():
        # getting the edge with the lowest cost
        cost, node = pq.get()

        # this is a mandatory check, there could be multiple edges that contain this node and the node would have been picked after they were added.
        if node in vis:
            continue # have already popped this edge

        total_cost += cost
        vis.add(node)

        # else need to put all the edges from this node in the pq
        for nbr, edgeCost in adj_list[node]:
            # can put the vis check here(not necessary but saves memory and some time of pq operations put and get) to not put the nodes which are already picked up in pq
            if nbr not in vis:
                pq.put((edgeCost, nbr))

    return total_cost


if __name__ == "__main__":
    adj_list = {
        # Component A
        0: [(1, 2), (2, 6)],
        1: [(0, 2), (2, 3)],
        2: [(0, 6), (1, 3)],
        
        # Component B
        3: [(4, 4)],
        4: [(3, 4), (5, 5)],
        5: [(4, 5)],
        
        # Component C
        6: []
    }
    vis = set()
    cost = 0
    for node in adj_list:
        if node not in vis:
            # this is a new component
            cost += prims(adj_list, node, vis)

    print(f"min total cost to visit all the nodes: {cost}")


 