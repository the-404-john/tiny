import sys

from cli import CLI


def main() -> None:
    sys.setrecursionlimit(10_000)

    err = CLI(sys.args)

    if isinstance(err, Error):
        pass

    sys.exit()


if __name__ == "__main__":
    main()
