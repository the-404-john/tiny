from __future__ import annotations

import os
import sys

from enum   import Enum
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from tokenizer import Token


# NOTE: Rust-like message, the header comes from the ErrorCode, the label
#       under the carets is the additional message of the Error:
#
#         error[E012]: undeclared identifier
#          --> prog.c:3:12
#           |
#         3 |     return x + 1;
#           |            ^ `x` is not declared in this scope
#
#       Without a token (or source) only the header is printed, with the
#       label after a colon. tiny exits with the number of the code
#
#       On a terminal the header and the carets with the label are red


class ErrorCode(Enum):
    # ---- command line, source file --------------------------------------
    E001 = "invalid command-line usage"
    E002 = "cannot read source file"
    E003 = "source file is not valid UTF-8"
    E004 = "program is nested too deeply"

    # ---- tokens, syntax -------------------------------------------------
    E005 = "unterminated comment"
    E006 = "not supported by tiny"
    E007 = "invalid character"
    E008 = "invalid integer literal"
    E009 = "integer literal is too large"
    E010 = "unexpected token"
    E011 = "invalid declaration"

    # ---- analysis -------------------------------------------------------
    E012 = "undeclared identifier"
    E013 = "redefinition"
    E014 = "conflicting declaration"
    E015 = "function is never defined"
    E016 = "`main` is not defined"
    E017 = "invalid `main` signature"
    E018 = "mismatched types"
    E019 = "invalid cast"
    E020 = "invalid operand type"
    E021 = "incompatible operand types"
    E022 = "invalid use of `void *`"
    E023 = "incomplete type"
    E024 = "invalid array size"
    E025 = "expression is not assignable"
    E026 = "cannot take the address"
    E027 = "called object is not a function"
    E028 = "wrong number of arguments"
    E029 = "no such member"
    E030 = "not a constant expression"
    E031 = "undefined behaviour in constant expression"
    E032 = "enum constant out of range"
    E033 = "too many initializers"
    E034 = "invalid designator"
    E035 = "`break` or `continue` outside a loop"
    E036 = "invalid return"

    # ---- runtime --------------------------------------------------------
    E037 = "assertion failed"
    E038 = "invalid use of null pointer"
    E039 = "out-of-bounds access"
    E040 = "access through a pointer of the wrong type"
    E041 = "use of an object after its lifetime ended"
    E042 = "pointers into different objects"
    E043 = "read of uninitialized memory"
    E044 = "signed integer overflow"
    E045 = "invalid shift"
    E046 = "division by zero"
    E047 = "missing return value"
    E048 = "stack overflow"
    E049 = "interrupted"

    # ---- analysis, added later ------------------------------------------
    E050 = "function used as a value"


# The exit status of tiny for each error: the number of its code
EXIT_CODES: dict[ErrorCode, int] = {
    code: int(code.name[1:]) for code in ErrorCode
}


# Width of a tab in the snippet
TAB = "    "

RED = "\033[31m"
RESET = "\033[0m"


def use_color() -> bool:
    # NOTE: Only a terminal gets colours, NO_COLOR (https://no-color.org)
    #       turns them off when it is set and not empty
    return sys.stderr.isatty() and os.environ.get("NO_COLOR", "") == ""


def paint(text: str, color: bool) -> str:
    if not color:
        return text

    return f"{RED}{text}{RESET}"


class Error:
    def __init__(self,
                 code: ErrorCode,
                 label: str = "",
                 token: Token | None = None) -> None:
        self.code = code
        self.label = label
        self.token = token

        self.file_name: str | None = None
        self.buf: str | None = None

    def at(self, token: Token) -> Error:
        # NOTE: An error from a helper without a node gets the token of
        #       the nearest caller that has one, a token set closer to
        #       the cause stays
        if self.token is None:
            self.token = token

        return self

    def source(self, file_name: str, buf: str) -> Error:
        self.file_name = file_name
        self.buf = buf

        return self

    def header(self) -> str:
        return f"error[{self.code.name}]: {self.code.value}"

    def snippet(self,
                file_name: str,
                buf: str,
                token: Token,
                color: bool) -> str:
        line_start = buf.rfind("\n", 0, token.start) + 1
        line_end = buf.find("\n", token.start)

        if line_end == -1:
            line_end = len(buf)

        line_no = str(token.line + 1)
        col = token.start - line_start + 1
        pad = " " * len(line_no)

        # NOTE: A token over more lines (a comment) is marked on its
        #       first line, the end of file is marked by one caret
        text = buf[line_start:line_end].replace("\t", TAB)
        lead = buf[line_start:token.start].replace("\t", TAB)
        span = buf[token.start:min(token.end, line_end)].replace("\t", TAB)

        indent = " " * len(lead)
        marks = f"{'^' * max(1, len(span))} {self.label}".rstrip()

        return "\n".join([
            f"{pad}--> {file_name}:{line_no}:{col}",
            f"{pad} |",
            f"{line_no} | {text}".rstrip(),
            f"{pad} | {indent}{paint(marks, color)}",
        ])

    def render(self, color: bool) -> str:
        if self.token is None or \
           self.file_name is None or \
           self.buf is None:
            if self.label == "":
                return paint(self.header(), color)

            return paint(f"{self.header()}: {self.label}", color)

        snippet = self.snippet(self.file_name, self.buf, self.token, color)
        return f"{paint(self.header(), color)}\n{snippet}"

    def __str__(self) -> str:
        return self.render(False)
