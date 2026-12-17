"""Etape 4 : generer des puzzles aleatoires (toujours solubles)."""
import random
from src.solvable import is_solvable


def neighbors(state: tuple[int, ...], n: int):
    """Tous les etats atteignables en un coup (la case vide echange avec une voisine)."""
    z = state.index(0)
    r, c = divmod(z, n)
    for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        nr, nc = r + dr, c + dc
        if 0 <= nr < n and 0 <= nc < n:
            t = nr * n + nc
            lst = list(state)
            lst[z], lst[t] = lst[t], lst[z]
            yield tuple(lst)

def random_state(goal: tuple[int, ...], n: int, rng: random.Random) -> tuple[int, ...]:
    """Melange uniforme. Si insoluble, on echange 2 tuiles (cela change la parite)."""
    tiles = list(goal)
    rng.shuffle(tiles)
    if not is_solvable(tuple(tiles), goal, n):
        i, j = [k for k, v in enumerate(tiles) if v][:2]
        tiles[i], tiles[j] = tiles[j], tiles[i]
    return tuple(tiles)


def scramble(goal: tuple[int, ...], n: int, moves: int, rng: random.Random) -> tuple[int, ...]:
    """K coups aleatoires depuis le but : soluble par construction, difficulte reglable."""
    state, previous = goal, None
    for _ in range(moves):
        options = [s for s in neighbors(state, n) if s != previous]
        previous, state = state, rng.choice(options)
    return state
