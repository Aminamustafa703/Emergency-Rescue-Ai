import heapq
import math

from data import NODES, ROADS


def road_id(a, b):
    return "|".join(sorted([a, b]))


def distance(a, b):
    return math.dist(NODES[a], NODES[b])


def neighbours(node, blocked):
    result = []
    for a, b, traffic in ROADS:
        if road_id(a, b) in blocked:
            continue
        if a == node:
            result.append((b, distance(a, b) * traffic))
        elif b == node:
            result.append((a, distance(a, b) * traffic))
    return result


def a_star(start, goal, blocked):
    queue = [(distance(start, goal), 0, start, [start])]
    visited = set()

    while queue:
        estimate, cost, node, path = heapq.heappop(queue)
        if node == goal:
            return {"path": path, "minutes": cost, "explored": len(visited) + 1}
        if node in visited:
            continue
        visited.add(node)

        for next_node, road_cost in neighbours(node, blocked):
            if next_node not in visited:
                new_cost = cost + road_cost
                total = new_cost + distance(next_node, goal)
                heapq.heappush(queue, (total, new_cost, next_node, path + [next_node]))

    return None


def nearest_station(stations, goal, blocked):
    best = None
    for station in stations:
        route = a_star(station, goal, blocked)
        if route is not None and (best is None or route["minutes"] < best["minutes"]):
            best = route
    return best
