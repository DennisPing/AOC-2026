import math
from collections import defaultdict, deque
from pathlib import Path
# from pprint import pprint

type Graph = dict[int, set[int]]

def part1(graph: Graph) -> int:
    # The center is the node with the smallest "max distance"
    # The center node can reach every other node the fastest
    center = -1
    smallest_max_dist = math.inf

    for node in graph:
        dist = max_distance(graph, node)
        if dist < smallest_max_dist:
            smallest_max_dist = dist
            center = node
    return center

def max_distance(graph: Graph, start: int) -> int:
    queue = deque([(start, 0)]) # (node, distance)
    visited = {start}
    farthest = 0

    # Do BFS and find the farthest node from "start"
    while queue:
        current, dist = queue.popleft()
        farthest = dist

        for nb in graph.get(current, ()):
            if nb not in visited:
                visited.add(nb)
                queue.append((nb, dist+1))
    return farthest


def parse_input(filename: str) -> Graph:
    lines = Path(filename).read_text().splitlines()
    graph: Graph = defaultdict(set)

    for line in lines:
        u, nbs = line.split("-")
        u = int(u)
        for v in nbs.split(","):
            v = int(v)
            graph[u].add(v)
            graph[v].add(u)

    print(graph[1])
    return graph

def main() -> None:
    graph = parse_input("input.txt")
    # pprint(graph)
    print(part1(graph))

if __name__ == "__main__":
    main()