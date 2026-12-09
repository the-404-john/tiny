from nodes      import Int
from limits     import *


Offset = int


class ValType:
    pass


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
        self.size = base_type.size * length
        self.align = base_type.align

        self.length = length
        self.base_type = base_type


class EnumValType(ValType):
    def __init__(self,
                 iden: str | None,
                 members: dict[str, IntVal]) -> None:
        self.size = DEFAULT_INT_SIZE[Int.int]
        self.align = DEFAULT_INT_SIZE[Int.int]

        self.iden = iden
        self.members = members


Field = tuple[str | None, ValType]


class Member:
    def __init__(self, val_type: ValType, byte_idx: int) -> None:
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
        self.members = dict()

        for (member_iden, member_type) in members:
            self.add_member(member_iden, member_type)
            self.align = max(self.align, member_type.align)

        self.size += -self.size % self.align

    def add_member(self,
                   member_iden: str,
                   member_type: ValType) -> None:
        padding = -self.size % member_type.align
        byte_idx = self.size + padding

        self.size += padding + member_type.size
        self.members[member_iden] = Member(member_type, byte_idx)


SCALAR_VAL_TYPES = (
    BoolValType,
    IntValType,
    PtrValType,
    NullValType,
    EnumValType
)


def val_type_eq(fst: ValType, snd: ValType) -> bool:
    if type(fst) is not type(snd):
        return False

    if isinstance(fst, (VoidValType, NullValType, BoolValType)):
        return True

    if isinstance(fst, IntValType):
        return fst.size == snd.size and fst.signed == snd.signed

    if isinstance(fst, PtrValType):
        return val_type_eq(fst.base_type, snd.base_type)

    if isinstance(fst, ArrValType):
        return fst.length == snd.length and \
               val_type_eq(fst.base_type, snd.base_type)

    if isinstance(fst, (EnumValType, StructValType)):
        return fst is snd

    assert False


def val_type_contains(val_type: ValType,
                      byte_idx: int,
                      sub_val_type: ValType) -> bool:
    if byte_idx == 0 and eq_val_type(val_type, sub_val_type):
        return True

    if isinstance(val_type, ArrValType):
        base_type = val_type.base_type
        idx, rest = divmod(byte_idx, base_type.size)

        if not (0 <= idx < val_type.length):
            return False

        return val_type_contains(base_type, rest, sub_val_type)

    if isinstance(val_type, StructValType):
        for member in val_type.members.values():
            start = member.byte_idx
            end   = member.byte_idx + member.val_type.size

            if start <= byte_idx < end:
                return val_type_contains(
                    member.val_type, byte_idx - start, sub_val_type
                )

        return False

    return False


def val_type_comparible(fst: ValType, snd: ValType) -> bool:
    pass


def default_int_type() -> IntValType:
    return IntValType(
        DEFAULT_INT_SIZE[Int.int],
        DEFAULT_INT_SIGNEDNESS == Sign.signed
    )


def max_int_type() -> IntValType:
    return IntValType(
        DEFAULT_INT_SIZE[Int.long_long],
        False
    )
