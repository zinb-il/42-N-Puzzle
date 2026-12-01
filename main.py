import sys
from parsing import parse_file


def main():
    try:
        if len(sys.argv) != 2:
            raise AssertionError("You're allowed for one argument")
        parse_file(sys.argv[1])
    except AssertionError as err:
        print(f"AssertionError: {err}")
    except Exception as err:
        print(f"Unexpected error: {type(err).__name__}: {err}")


if __name__ == "__main__":
    main()
