from __future__ import annotations

from enum  import Enum

from error import *


SUPPORTED_KEYWORDS: set[str] = {
    "assert", "NULL",

    "bool", "break", "char", "const", "continue", "do",  "else",
    "enum", "false", "for", "if", "int", "long", "nullptr", "return",
    "short", "signed", "sizeof", "static", "struct", "true",
    "unsigned", "void", "while"
}

KEYWORDS: set[str] = SUPPORTED_KEYWORDS | {
    "alignas", "alignof", "auto", "case", "constexpr", "default",
    "double", "extern", "float", "goto", "inline", "register",
    "restrict", "static_assert", "switch", "thread_local", "typedef",
    "typeof", "typeof_unqual", "union", "volatile",  "_Atomic",
    "_BitInt", "_Complex", "_Decimal128", "_Decimal32", "_Decimal64",
    "_Generic", "_Imaginary", "_Noreturn"
}

PUNCTS: list[list[str]] = [
    ["<<=", ">>="],
    ["->",
     "++", "--",
     "<<", ">>", "<=", ">=", "==", "!=", "&&", "||",
     "*=", "/=", "%=", "+=", "-=", "&=", "^=", "|="],
    ["[", "]", "(", ")", "{", "}", ".",
     "&", "*", "+", "-", "~", "!",
     "/", "%", "<", ">", "^", "|",
     "?", ":", ";",
     "=", ","]
]

MAX_KEYWORD_LEN: int = max(len(keyword) for keyword in KEYWORDS)

UNSUPPORTED_CHARS: dict[str, str] = {
    "'": "character literals are not supported",
    '"': "string literals are not supported",
    "#": "the preprocessor is not supported",
}


class Tag(Enum):
    iden           = "identifier"
    keyword        = "keyword"
    punct          = "punctuator"
    num_lit        = "number literal"
    line_cmt       = "line comment"
    multi_line_cmt = "multi-line comment"
    eof            = "end of file"


class Token:
    def __init__(self,
                 tag: Tag,
                 line: int,
                 start: int,
                 end: int) -> None:
        self.tag = tag
        self.line = line
        self.start, self.end = start, end


class Tokenizer:
    def __init__(self, buf: str) -> None:
        self.idx = 0
        self.line = 0
        self.buf = buf

    def is_ascii_alnum(self, char: str) -> bool:
        return char.isalnum() and char.isascii()

    def is_ascii_digit(self, char: str) -> bool:
        return char.isdigit() and char.isascii()

    def is_space(self, char: str) -> bool:
        return char.isspace() and char.isascii()

    def pos(self) -> int:
        return self.idx

    def peek(self) -> str:
        if self.idx >= len(self.buf):
            return '\0'

        return self.buf[self.idx]

    def peek_many(self, length: int) -> str:
        chunk = self.buf[self.idx:self.idx + length]
        return chunk.ljust(length, '\0')

    def fetch(self) -> str:
        char = self.peek()
        self.idx += 1
        self.line += char == '\n'

        return char

    def fetch_many(self, length: int) -> str:
        string = self.peek_many(length)
        self.idx  += length
        self.line += string.count('\n')

        return string

    def match(self, string: str) -> bool:
        if self.buf.startswith(string, self.idx):
            self.idx  += len(string)
            self.line += string.count('\n')
            return True

        return False

    def invalid(self,
                code: ErrorCode,
                label: str,
                token: Token) -> Error:
        while self.peek() != '\n' and self.peek() != '\0':
            self.fetch()

        self.match("\n")
        return Error(code, label, token)

    def num_lit(self) -> Error | Token:
        line, start = self.line, self.pos()

        while self.is_ascii_alnum(self.peek()):
            self.fetch()

        return Token(Tag.num_lit, line, start, self.pos())

    def line_comment(self) -> Token:
        line, start = self.line, self.pos()

        self.fetch_many(2)

        while self.peek() != '\n' and self.peek() != '\0':
            self.fetch()

        self.match('\n')
        return Token(Tag.line_cmt, line, start, self.pos())

    def multi_line_comment(self) -> Error | Token:
        line, start = self.line, self.pos()

        self.fetch_many(2)

        while True:
            if self.peek() == '\0':
                token = Token(Tag.multi_line_cmt, line, start, start + 2)
                label = "this comment is never closed with `*/`"

                return self.invalid(ErrorCode.E005, label, token)

            if self.fetch() == '*' and self.match('/'):
                break

        return Token(Tag.multi_line_cmt, line, start, self.pos())

    def keyword_or_iden(self) -> Error | Token:
        line, start = self.line, self.pos()

        while self.is_ascii_alnum(self.peek()) or self.peek() == '_':
            self.fetch()

        end = self.pos()

        string = self.buf[start:end]

        if len(string) <= MAX_KEYWORD_LEN and string in KEYWORDS:
            if string not in SUPPORTED_KEYWORDS:
                token = Token(Tag.keyword, line, start, end)
                label = f"`{string}` is not supported"

                return self.invalid(ErrorCode.E006, label, token)

            tag = Tag.keyword
        else:
            tag = Tag.iden

        return Token(tag, line, start, end)

    def punct(self) -> Error | Token:
        line, start = self.line, self.pos()

        for punct_category in PUNCTS:
            for punct_str in punct_category:
                if self.match(punct_str):
                    return Token(Tag.punct, line, start, self.pos())

        char = self.peek()
        token = Token(Tag.punct, line, start, start + 1)

        if char in UNSUPPORTED_CHARS:
            label = UNSUPPORTED_CHARS[char]
            return self.invalid(ErrorCode.E006, label, token)

        if char.isprintable() and not char.isspace():
            shown = f"`{char}`"
        else:
            shown = f"U+{ord(char):04X}"

        label = f"{shown} is not a valid token"
        return self.invalid(ErrorCode.E007, label, token)

    def whitespace(self) -> None:
        while self.is_space(self.peek()):
            self.fetch()

    def next(self) -> Error | Token:
        self.whitespace()

        if self.peek() == '\0':
            return Token(Tag.eof, self.line, self.pos(), self.pos())

        if self.is_ascii_digit(self.peek()):
            return self.num_lit()

        if self.is_ascii_alnum(self.peek()) or self.peek() == '_':
            return self.keyword_or_iden()

        if self.peek_many(2) == "//":
            return self.line_comment()

        if self.peek_many(2) == "/*":
            return self.multi_line_comment()

        return self.punct()
