import heapq

def _collect_nodes_and_graph(deps):
    """Return all unique task nodes, adjacency list (prereq -> dependent), and in-degrees."""
    nodes = set(deps.keys())
    dependents = {node: [] for node in nodes}
    in_degree = {node: 0 for node in nodes}

    for task, prereqs in deps.items():
        for prereq in prereqs:
            if prereq not in nodes:
                nodes.add(prereq)
                dependents[prereq] = []
                in_degree[prereq] = 0
            dependents[prereq].append(task)
            in_degree[task] += 1

    return nodes, dependents, in_degree


def has_cycle(deps):
    """Return True if the task dependency graph contains a cycle, else False."""
    nodes, _, _ = _collect_nodes_and_graph(deps)
    return len(topological_order(deps)) != len(nodes)


def topological_order(deps):
    """Return the lexicographically smallest valid topological order, or [] if a cycle exists."""
    nodes, dependents, in_degree = _collect_nodes_and_graph(deps)

    ready = [node for node, deg in in_degree.items() if deg == 0]
    heapq.heapify(ready)

    order = []
    while ready:
        current = heapq.heappop(ready)
        order.append(current)

        for nxt in dependents[current]:
            in_degree[nxt] -= 1
            if in_degree[nxt] == 0:
                heapq.heappush(ready, nxt)

    return order if len(order) == len(nodes) else []


def count_retries(runs):
    """Return the total non-negative retries (attempts - 1) across all task runs."""
    return sum(max(0, run.get("attempts", 0) - 1) for run in runs)
