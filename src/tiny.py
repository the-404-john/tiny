from __future__ import annotations

import sys

from cli   import CLI
from error import Error, EXIT_CODES, use_color


def main() -> int:
    sys.setrecursionlimit(10_000)

    result = CLI(sys.argv).exec()
    if isinstance(result, Error):
        print(result.render(use_color()), file=sys.stderr)
        return EXIT_CODES[result.code]

    return result


if __name__ == "__main__":
    sys.exit(main())
