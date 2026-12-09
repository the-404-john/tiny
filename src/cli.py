from tree  import *
from eval  import *
from build import *
from error import *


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
    def __init__(self, args: list[int]) -> None:
        self.idx = 1
        self.args = args

    def is_cfile(self, word: str | None) -> bool:
        return word is not None and word.endswith(".c")

    def peek(self) -> str | None:
        if self.idx >= len(self.args):
            return None

        return self.args[self.idx]

    def fetch(self) -> str:
        word = self.peek()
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
        if not self.is_cfile(self.peek()):
            return Error()

        return Build(self.fetch()).build()

    def run(self, ast: Ast, is_debug: bool) -> Error | None:
        try:
            return Eval(ast, True).evaluate()
        except KeyboardInterrupt:
            return Error()

    def cmd_help(self) -> Error | None:
        self.expect("help")

        print(HELP_MSG)

        if self.peek() is not None:
            return Error()

    def cmd_check(self) -> Error | None:
        self.expect("check")

        ast = self.build()

        if isinstance(ast, Error):
            return ast

    def cmd_debug(self) -> Error | None:
        self.expect("debug")

        ast = self.build()

        if isinstance(ast, Error):
            return ast

        return self.run(ast, True)

    def cmd_eval(self) -> Error | None:
        ast = self.build()

        if isinstance(ast, Error):
            return ast

        return self.run(ast, False)

    def exec(self) -> Error | None:
        if self.check("help"):
            return self.cmd_help()

        if self.check("check"):
            return self.cmd_check()

        if self.check("debug"):
            return self.cmd_debug()

        return self.cmd_eval()
