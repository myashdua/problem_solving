# for undirected graph we can just check if the node we are encountering now is already vis and is not the parent node then cycle is present
# for this can use bfs/dfs

def dfs(adj_list, node, vis, parent):
    vis.add(node)

    for nbr in adj_list[node]:
        if nbr not in vis:
            if dfs(adj_list, nbr, vis, node):
                return True
        elif nbr != parent: # nbr in vis and is not parent so cycle is there
            return True
    
    return False

    
if __name__ == "__main__":
    graph_with_cycle = {
        1: [2, 3],
        2: [1, 4, 5],
        3: [1, 6],
        4: [2, 5],
        5: [2, 4],
        6: [3]
    }
    result = dfs(graph_with_cycle, 1, set(), 1)
    print(result)

    graph_without_cycle = {
        1: [2, 3],
        2: [1, 4, 5],
        3: [1, 6],
        4: [2],
        5: [2],
        6: [3]
    }

    result = dfs(graph_without_cycle, 1, set(), 1)
    print(result)