"""Etapes 6 et 9 : A* et ses variantes (uniform-cost, greedy)."""
import heapq
import itertools

from src.generator import neighbors

# poids (wg, wh) dans f = wg * g + wh * h
MODES = {
    "astar": (1, 1),
    "uniform": (1, 0),
    "greedy": (0, 1),
}


def solve(start, goal, n, h, mode="astar"):
    """Renvoie un dict {path, selected, memory} ou None si aucune solution."""
    wg, wh = MODES[mode]
    tie = itertools.count()

    # Meilleur coût connu pour chaque état découvert.
    # Regroupe les états ouverts et déjà explorés.
    g_cost = {start: 0}

    parent = {start: None}
    h0 = h(start) if wh else 0
    heap = [(wh * h0, h0, next(tie), 0, start)]
    selected = 0
    max_memory = 1

    while heap:
        f, hv, _, g, state = heapq.heappop(heap)
        # Ignore les chemins devenus obsolètes.
        if g > g_cost[state]:
            continue
        selected += 1

        if state == goal:
            path = []
            while state is not None:
                path.append(state)
                state = parent[state]
            path.reverse()
            return {"path": path, "selected": selected, "memory": max_memory}

        for nb in neighbors(state, n):
            ng = g + 1
            # Accepte un nouvel état ou un chemin moins coûteux
            # en mode A* et Uniform-Cost.
            old = g_cost.get(nb)
            if old is None or (wg and ng < old):
                g_cost[nb] = ng
                parent[nb] = state
                max_memory = max(max_memory, len(g_cost))
                hn = h(nb) if wh else 0
                heapq.heappush(heap, (wg * ng + wh * hn, hn, next(tie), ng, nb))
    return None
