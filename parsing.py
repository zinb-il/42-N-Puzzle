import os
from src.n_puzzle import NPuzzle

def parse_file(_dir: str) -> NPuzzle | None:
    """this fonction is for openning a file

    Args:
        _dir (str): file path
    """
    try:
        puzzle = NPuzzle()
        lines = None
        with open(_dir, 'r') as f:
            lines = f.read().splitlines()
        if not lines or not len(lines):
            raise AssertionError ("The file is empty")
        s = 0
        for indx, ln in enumerate(lines):
            if ln[0] == "#":
                continue
            ln = [i for i in ln.split("#") if i.isdigit]
            if not len(ln):
                continue
            if len(ln) == 1 and not puzzle.size:
                if not ln[0].isdigit() or int(ln[0]) < 3:
                    raise AssertionError ("Your map is invalid")
                puzzle.size = int(ln[0])
                continue
            lst = [int(i) for i in ln[0].split() if i.isdigit]
            if len(lst) != puzzle.size:
                raise AssertionError ("Your map is invalid")
            s += sum(lst)
            try :
                col = lst.index(0)
                if col >= 0:
                    puzzle.z_po = (len(puzzle.taquin), col)
            except:
                pass
            puzzle.taquin.append(lst)
        if s != ((puzzle.size ** 2 - 1) * puzzle.size ** 2 // 2):
            raise AssertionError ("Your map is invalid")
    except AssertionError as err:
        print(f"AssertionError: {err}")
    except Exception as err:
        print(f"Unexpected error: {type(err).__name__}: {err}")
        