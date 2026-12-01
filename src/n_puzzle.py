class NPuzzle:
    """This class is for my nPuzzle."""

    def __init__(
        self,
        size: int = 0,
        taquin: list[list[int]] | None = None,
        z_po: tuple[int, int] = (0, 0),
    ):
        self.taquin = taquin if taquin is not None else []
        self.size  = size
        self.z_po  = z_po