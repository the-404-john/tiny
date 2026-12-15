from __future__ import annotations

from value_type import *
from memory     import *
from limits     import *


class Val:
    pass


LVal   = MemBlock
RVal   = Val
Result = LVal | RVal


class BoolVal(Val):
    def __init__(self, val: bool) -> None:
        self.val = val
        self.val_type = BoolValType()


class IntVal(Val):
    def __init__(self, val: int, val_type: IntValType) -> None:
        self.val = val
        self.val_type = val_type


class PtrVal(Val):
    def __init__(self,
                 val: tuple[MemBlock, Offset] | None,
                 val_type: PtrValType | NullValType) -> None:
        self.val = val
        self.val_type = val_type


class ArrVal(Val):
    def __init__(self,
                 val: list[Val | None],
                 val_type: ArrValType) -> None:
        self.val = val
        self.val_type = val_type


class StructVal(Val):
    def __init__(self,
                 val: dict[str, Val | None],
                 val_type: StructValType) -> None:
        self.val = val
        self.val_type = val_type
