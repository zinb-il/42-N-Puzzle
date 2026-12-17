"""Etape 5 : les heuristiques (toutes admissibles).

Chaque fonction make_xxx(goal, n) renvoie une fonction h(state) -> int.
"""


def make_manhattan(goal, n):
    """Somme des distances |dl| + |dc| de chaque tuile a sa place finale."""
    target = {v: divmod(i, n) for i, v in enumerate(goal)}

    def h(state):
        total = 0
        for i, v in enumerate(state):
            if v:
                gr, gc = target[v]
                total += abs(gr - i // n) + abs(gc - i % n)
        return total
    return h


def make_misplaced(goal, n):
    """Nombre de tuiles qui ne sont pas a leur place."""
    def h(state):
        return sum(1 for v, g in zip(state, goal) if v and v != g)
    return h


def _longest_increasing(seq):
    """Longueur de la plus longue sous-suite strictement croissante."""
    best = [1] * len(seq)
    for i in range(len(seq)):
        for j in range(i):
            if seq[j] < seq[i] and best[j] + 1 > best[i]:
                best[i] = best[j] + 1
    return max(best, default=0)


def make_linear_conflict(goal, n):
    """Manhattan + 2 par tuile a sortir de sa ligne/colonne pour supprimer les conflits."""
    manhattan = make_manhattan(goal, n)
    target = {v: divmod(i, n) for i, v in enumerate(goal)}

    def h(state):
        total = manhattan(state)
        for r in range(n):
            cols = [target[state[r * n + c]][1] for c in range(n)
                    if state[r * n + c] and target[state[r * n + c]][0] == r]
            total += 2 * (len(cols) - _longest_increasing(cols))
        for c in range(n):
            rows = [target[state[r * n + c]][0] for r in range(n)
                    if state[r * n + c] and target[state[r * n + c]][1] == c]
            total += 2 * (len(rows) - _longest_increasing(rows))
        return total
    return h


HEURISTICS = {
    "manhattan": make_manhattan,
    "misplaced": make_misplaced,
    "linear": make_linear_conflict,
}
