for _ in range(int(input())):
    input()
    v = int(input())
    graph = {}
    for _ in range(v):
        graph[v] = []
        line = list(map(int, input().split()))
        for i in range(1, len(line), 2):
            vertex = line[i]
            w = line[i + 1]
            graph[v].append(vertex,w)
    print(graph)


    q = int(input())
    for _ in range(q):
        source,dest,moves = list(map(int, input().split()))


