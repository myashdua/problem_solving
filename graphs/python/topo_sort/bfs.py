# atleast one node will be which has indegree as 0, will push that into the queue
# will decrease the indegree of the nbrs by 1, should free some of the nodes, if not other node with indegress 0 when vis after this will decrease their indegree to 0
# now will push all of these to queue and so on

from collections import defaultdict, deque

def bfs(adj_list):
    indegree = defaultdict(int)
    for node in adj_list:
        if node not in indegree:
            indegree[node] = 0 # this needs to be done for those nodes whose indegree is 0
        for nbr in adj_list[node]:
            indegree[nbr] += 1

    queue = deque()
    print(indegree)
    for node in indegree:
        print()
        if indegree[node] == 0:
            queue.append(node)

    while queue:
        node = queue.popleft()

        for nbr in adj_list[node]:
            indegree[nbr] -= 1
            if indegree[nbr] == 0:
                queue.append(nbr)


if __name__ == "__main__":
    # A Directed Acyclic Graph (DAG)
    adj_list = {
        5: [2, 0],
        4: [0, 1],
        2: [3],
        3: [1],
        0: [],
        1: []
    }
    bfs(adj_list)
