from collections import deque

def bfs(adj_list: dict[int, list[int]], node: int, vis: set[int]) -> None:
    queue = deque()
    queue.append(node)

    vis.add(node)

    while queue:
        cur_node = queue.popleft()

        print(f"{cur_node}")

        # now need to add all the nbrs of this node into the queue
        for nbr in adj_list[cur_node]:
            if nbr not in vis:
                queue.append(nbr)
                vis.add(nbr)

    return

if __name__ == "__main__":
    graph = {
        1: [2, 3],
        2: [4, 5],
        3: [6, 7],
        4: [8],
        5: [9],
        6: [10],
        7: [8],  # Cross-edge: 7 connects to 8 (which is also connected to 4)
        8: [],
        9: [],
        10: []
    }
    vis = set()
    bfs(graph, 1, vis)
    