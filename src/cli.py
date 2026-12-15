from __future__ import annotations

import sys

from tree  import Ast
from eval  import Eval
from build import Build
from error import Error, ErrorCode


HELP_MSG = """\
Usage:
    tiny       <file.c> Execute program
    tiny check <file.c> Perform static analysis
    tiny debug <file.c> Execute program and trace steps
    tiny help           Print this message

Arguments:
    <file.c>            Path to source file (must end in .c)
"""


class CLI:
    def __init__(self, argv: list[str]) -> None:
        self.idx = 1
        self.argv = argv

        self.file_name = ""

    def is_cfile(self, word: str | None) -> bool:
        return word is not None and word.endswith(".c")

    def peek(self) -> str | None:
        if self.idx >= len(self.argv):
            return None

        return self.argv[self.idx]

    def fetch(self) -> str:
        word = self.peek()
        assert word is not None

        self.idx += 1
        return word

    def check(self, word: str) -> bool:
        return self.peek() == word

    def expect(self, word: str) -> str:
        assert self.check(word)
        return self.fetch()

    def match(self, word: str) -> bool:
        if self.peek() == word:
            self.idx += 1
            return True

        return False

    def build(self) -> Error | Ast:
        word = self.peek()

        if not self.is_cfile(word):
            print(HELP_MSG, file=sys.stderr)

            if word is None:
                return Error(ErrorCode.E001, "missing source file")

            return Error(ErrorCode.E001, f"`{word}` is not a `.c` file")

        self.file_name = self.fetch()

        word = self.peek()
        if word is not None:
            print(HELP_MSG, file=sys.stderr)
            return Error(ErrorCode.E001, f"unexpected argument `{word}`")

        return Build(self.file_name).build()

    def run(self, ast: Ast, is_debug: bool) -> Error | int:
        try:
            result = Eval(ast, is_debug).evaluate()
        except KeyboardInterrupt:
            return Error(ErrorCode.E049)

        if isinstance(result, Error):
            return result.source(self.file_name, ast.buf)

        return result

    def cmd_help(self) -> Error | int:
        self.expect("help")

        word = self.peek()

        if word is not None:
            print(HELP_MSG, file=sys.stderr)
            return Error(ErrorCode.E001, f"unexpected argument `{word}`")

        print(HELP_MSG)
        return 0

    def cmd_check(self) -> Error | int:
        self.expect("check")

        ast = self.build()

        if isinstance(ast, Error):
            return ast

        return 0

    def cmd_debug(self) -> Error | int:
        self.expect("debug")

        ast = self.build()

        if isinstance(ast, Error):
            return ast

        return self.run(ast, True)

    def cmd_eval(self) -> Error | int:
        ast = self.build()

        if isinstance(ast, Error):
            return ast

        return self.run(ast, False)

    def exec(self) -> Error | int:
        # The exit status: what main returned, 0 for check and help
        if self.check("help"):
            return self.cmd_help()

        if self.check("check"):
            return self.cmd_check()

        if self.check("debug"):
            return self.cmd_debug()

        return self.cmd_eval()
