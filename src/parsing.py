from src.n_puzzle import NPuzzle


class PuzzleError(Exception):
    """Fichier illisible ou puzzle invalide (le message dit pourquoi)."""


def parse_file(path: str) -> NPuzzle:
    """Lit un fichier de puzzle et renvoie un NPuzzle.

    Format : '#' commence un commentaire (en debut ou en fin de ligne),
    la 1re ligne utile est la taille N, puis N lignes de N entiers.
    Leve PuzzleError au moindre probleme.
    """
    try:
        with open(path, "r") as f:
            raw_lines = f.read().splitlines()
    except UnicodeDecodeError:
        raise PuzzleError(f"'{path}' is not a text file")
    except OSError as err:
        raise PuzzleError(f"cannot read '{path}': {err.strerror}")

    size = None
    rows: list[list[int]] = []
    for number, raw in enumerate(raw_lines, start=1):
        line = raw.split("#", 1)[0].strip()
        if not line:
            continue
        tokens = line.split()
        if not all(t.isascii() and t.isdigit() for t in tokens):
            raise PuzzleError(f"ligne {number}: Seuls les nombres entiers positifs sont autorisés.")
        try:
            values = [int(t) for t in tokens]
        except ValueError:
            raise PuzzleError(
                f"ligne {number}: entier invalide ou trop grand"
    )

        if size is None:
            if len(values) != 1:
                raise PuzzleError(f"ligne {number}: on s'attendait à ce que ce soit uniquement la taille du puzzle")
            if values[0] < 2:
                raise PuzzleError(f"ligne {number}: la taille doit être d'au moins 2")
            size = values[0]
            continue

        if len(rows) == size:
            raise PuzzleError(f"ligne {number}: nombre de lignes trop élevé ({size} attendu)")
        if len(values) != size:
            raise PuzzleError(
                f"ligne {number}: {size} nombres attendus , {len(values)} obtenus")
        rows.append(values)

    if size is None:
        raise PuzzleError("le fichier est vide (aucune taille de puzzle détectée)")
    if len(rows) != size:
        raise PuzzleError(f"{size} lignes attendues, {len(rows)} lignes obtenues")

    flat = [v for row in rows for v in row]
    if sorted(flat) != list(range(size * size)):
        raise PuzzleError(
            f"les valeurs doivent être comprises exactement entre 0 et {size * size - 1}, chacune n'étant utilisée qu'une seule fois")

    return NPuzzle(size, tuple(flat))
