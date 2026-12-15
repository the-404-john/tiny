from __future__ import annotations

from nodes      import Int, Sign
from limits     import *


Offset = int


class ValType:
    size: int
    align: int


class VoidValType(ValType):
    pass


class NullValType(ValType):
    def __init__(self) -> None:
        self.size = PTR_SIZE
        self.align = PTR_SIZE


class BoolValType(ValType):
    def __init__(self) -> None:
        self.size = DEFAULT_INT_SIZE[Int.char]
        self.align = DEFAULT_INT_SIZE[Int.char]


class IntValType(ValType):
    def __init__(self, size: int, signed: bool) -> None:
        self.size = size
        self.align = size
        self.signed = signed


class PtrValType(ValType):
    def __init__(self, base_type: ValType) -> None:
        self.size = PTR_SIZE
        self.align = PTR_SIZE
        self.base_type = base_type


class ArrValType(ValType):
    def __init__(self, length: int, base_type: ValType) -> None:
        assert not isinstance(base_type, VoidValType)

        self.size = base_type.size * length
        self.align = base_type.align

        self.length = length
        self.base_type = base_type


Field = tuple[str, ValType]


class Member:
    def __init__(self, val_type: ValType, byte_idx: int) -> None:
        assert not isinstance(val_type, VoidValType)

        self.val_type = val_type
        self.byte_idx = byte_idx


class StructValType(ValType):
    def __init__(self,
                 iden: str | None,
                 members: list[Field] | None) -> None:
        self.iden = iden

        self.size = 0
        self.align = 1
        self.members: dict[str, Member] | None = None

        if members is not None:
            self.complete(members)

    def complete(self, members: list[Field]) -> None:
        for (member_iden, member_type) in members:
            self.add_member(member_iden, member_type)
            self.align = max(self.align, member_type.align)

        self.size += -self.size % self.align

    def add_member(self,
                   member_iden: str,
                   member_type: ValType) -> None:
        if self.members is None:
            self.members = dict()

        padding = -self.size % member_type.align
        byte_idx = self.size + padding

        self.size += padding + member_type.size
        self.members[member_iden] = Member(member_type, byte_idx)


SCALAR_VAL_TYPES = (
    BoolValType,
    IntValType,
    PtrValType,
    NullValType
)


def val_type_eq(fst: ValType, snd: ValType) -> bool:
    if type(fst) is not type(snd):
        return False

    if isinstance(fst, (VoidValType, NullValType, BoolValType)):
        return True

    if isinstance(fst, IntValType):
        assert isinstance(snd, IntValType)
        return fst.size == snd.size and fst.signed == snd.signed

    if isinstance(fst, PtrValType):
        assert isinstance(snd, PtrValType)
        return val_type_eq(fst.base_type, snd.base_type)

    if isinstance(fst, ArrValType):
        assert isinstance(snd, ArrValType)
        return fst.length == snd.length and \
               val_type_eq(fst.base_type, snd.base_type)

    if isinstance(fst, StructValType):
        return fst is snd

    raise AssertionError()


def val_type_contains(val_type: ValType,
                      byte_idx: int,
                      sub_val_type: ValType) -> bool:
    if byte_idx == 0 and val_type_eq(val_type, sub_val_type):
        return True

    if isinstance(val_type, ArrValType):
        base_type = val_type.base_type
        idx, rest = divmod(byte_idx, base_type.size)

        if not (0 <= idx < val_type.length):
            return False

        return val_type_contains(base_type, rest, sub_val_type)

    if isinstance(val_type, StructValType):
        if val_type.members is None:
            return False

        for member in val_type.members.values():
            start = member.byte_idx
            end   = member.byte_idx + member.val_type.size

            if start <= byte_idx < end:
                return val_type_contains(
                    member.val_type, byte_idx - start, sub_val_type
                )

        return False

    return False


def default_int_type() -> IntValType:
    return IntValType(
        DEFAULT_INT_SIZE[Int.int],
        DEFAULT_INT_SIGNEDNESS == Sign.signed
    )


def max_signed_type() -> IntValType:
    return IntValType(
        DEFAULT_INT_SIZE[Int.long_long],
        True
    )


def max_unsigned_type() -> IntValType:
    return IntValType(
        DEFAULT_INT_SIZE[Int.long_long],
        False
    )
