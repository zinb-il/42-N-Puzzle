class NPuzzle:
    """Un puzzle lu depuis un fichier (ou généré).

    taquin est un tuple à plat (immuable, donc hachable) :
        1 2 3
        8 0 4      ->   (1, 2, 3, 8, 0, 4, 7, 6, 5)
        7 6 5
    La case (ligne r, colonne c) est à l'indice r * size + c.
    """

    def __init__(self, size: int = 0, taquin: tuple[int, ...] = ()):
        self.size = size
        self.taquin = taquin

    @property
    def z_po(self) -> tuple[int, int]:
        """(ligne, colonne) de la case vide, calculée à la demande."""
        return divmod(self.taquin.index(0), self.size)
