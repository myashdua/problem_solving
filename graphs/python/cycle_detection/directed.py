# this method will work for both directed and undirected
# this method tracks what all nodes are right now in path_set that means are visited
# since directed edges, if from a to b and from b to c, b will not have a as nbr but present in the path_set since right now part of the current chain so still visited as true
# but will only check if nbr already present in the path_set

def dfs(adj_list, node, vis, path_set):
    vis.add(node)
    path_set.add(node)

    for nbr in adj_list[node]:
        if nbr in path_set:
            return True
        if nbr not in vis:
            if dfs(adj_list, nbr, vis, path_set):
                return True
            
    # now moving back/backtracking from this node so need to remove this from the path_set
    path_set.remove(node)

    return False


if __name__ == "__main__":
    graph_with_cycle = {
        1: [2, 5],
        2: [3],
        3: [4],
        4: [2],  # Back-edge creating the cycle
        5: []
    }
    result = dfs(graph_with_cycle, 1, set(), set())
    print(result)

    graph_without_cycle = {
        1: [2, 3],
        2: [4],
        3: [4],
        4: []
    }

    result = dfs(graph_without_cycle, 1, set(), set())
    print(result)
