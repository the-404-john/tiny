from tokenizer import *
from parser    import Parser
from nodes     import *
from error     import *


CMT_TAGS = {Tag.line_cmt, Tag.multi_line_cmt}


class Ast:
    def __init__(self, buf: str) -> None:
        self.buf = buf
        self.root: TransUnitDecl | None = None

    def build(self) -> Error | None:
        tokens = []
        tok = Tokenizer(self.buf)

        while True:
            token = tok.next()

            if isinstance(token, Error):
                return token

            if token.tag in CMT_TAGS:
                continue

            tokens.append(token)

            if token.tag == Tag.eof:
                break

        try:
            root = Parser(self.buf, tokens).parse()
        except RecursionError:
            return Error()

        if isinstance(root, Error):
            return root

        self.root = root
        return None
