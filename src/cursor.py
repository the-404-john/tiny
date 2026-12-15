from __future__ import annotations

from typing import TYPE_CHECKING, Generic, Protocol, TypeVar

from nodes  import *
from error  import *

if TYPE_CHECKING:
    import analysis


class HasIden(Protocol):
    @property
    def iden(self) -> str: ...


T = TypeVar("T", bound=HasIden)


class Cursor(Generic[T]):
    def __init__(self, fields: list[T]) -> None:
        self.idx = 0
        self.fields = fields

    def next(self) -> Error | T:
        if self.idx >= len(self.fields):
            return Error(ErrorCode.E033, "there are no more members")

        field = self.fields[self.idx]
        self.idx += 1

        return field

    def seek(self, iden: str) -> Error | T:
        for idx, field in enumerate(self.fields):
            if iden == field.iden:
                self.idx = idx
                return self.next()

        return Error(ErrorCode.E029, f"there is no member `{iden}`")

    def is_done(self) -> bool:
        return self.idx >= len(self.fields)


class ElemCursor:
    def __init__(self, elems: list[Expr | Init]) -> None:
        self.idx = 0
        self.elems = elems

        self.result: analysis.Result | None = None

    def peek(self) -> Expr | Init | None:
        if self.idx >= len(self.elems):
            return None

        return self.elems[self.idx]

    def next(self) -> None:
        self.idx += 1
        self.result = None

