"""Etape 3 : le puzzle est-il soluble ?"""


def count_inversions(perm: list[int]) -> int:
    """Nombre de paires (i < j) avec perm[i] > perm[j]."""
    count = 0
    for i in range(len(perm)):
        for j in range(i + 1, len(perm)):
            if perm[i] > perm[j]:
                count += 1
    return count


def is_solvable(state: tuple[int, ...], goal: tuple[int, ...], n: int) -> bool:
    """Soluble <=> parite des inversions == parite de la distance de la case vide.

    1. On numerote chaque valeur selon sa place dans le but (case vide comprise).
    2. On compte les inversions de la liste obtenue.
    3. On calcule la distance de Manhattan de la case vide a sa place finale.
    """
    goal_index = {value: i for i, value in enumerate(goal)}
    perm = [goal_index[value] for value in state]
    inversions = count_inversions(perm)

    r, c = divmod(state.index(0), n)
    gr, gc = divmod(goal.index(0), n)
    blank_distance = abs(r - gr) + abs(c - gc)

    return inversions % 2 == blank_distance % 2
