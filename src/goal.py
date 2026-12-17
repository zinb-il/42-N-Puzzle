"""Etape 2 : l'etat final en escargot et l'affichage d'un etat."""


def snail_goal(n: int) -> tuple[int, ...]:
    """Etat final en escargot pour un plateau n x n (0 = case vide)."""
    grid = [[0] * n for _ in range(n)]
    x = y = 0 
    dx, dy = 1, 0
    for value in range(1, n * n):
        grid[y][x] = value
        nx, ny = x + dx, y + dy
        if not (0 <= nx < n and 0 <= ny < n) or grid[ny][nx] != 0:
            dx, dy = -dy, dx
            nx, ny = x + dx, y + dy
        x, y = nx, ny
    return tuple(v for row in grid for v in row)


def format_state(state: tuple[int, ...], n: int) -> str:
    """Affiche un etat sur n lignes, la case vide est notee '.'."""
    width = len(str(n * n - 1))
    lines = []
    for r in range(n):
        row = state[r * n:(r + 1) * n]
        lines.append(" ".join(("." if v == 0 else str(v)).rjust(width) for v in row))
    return "\n".join(lines)
