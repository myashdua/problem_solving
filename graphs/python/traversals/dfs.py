# given a node need to visit all other nodes that can be reached from this node
# so we visit this and let recursion take care of all the other things
def dfs(adj_list: dict[int, list[int]], node: int, vis: set[int]) -> None:
    # when this function will be called the first time, node will not be visited
    vis.add(node)

    print(f"{node}")

    # visiting all the nbrs in the adj list if not already visited
    for nbr in adj_list[node]:
        if nbr not in vis:
            dfs(adj_list, nbr, vis)

    return


if __name__ == "__main__":
    graph = {
        1: [2, 3, 4],
        2: [5, 6],
        3: [7],
        4: [8, 9],
        5: [10],
        6: [],
        7: [],
        8: [],
        9: [],
        10: []
    }
    vis = set()
    dfs(graph, 1, vis)

"""

        1
      / | \
     2  3  4
    / \  |  / \
   5   6 7 8   9
   |
   10

"""