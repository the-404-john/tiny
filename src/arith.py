from __future__ import annotations

from nodes      import *
from value      import *
from value_type import *
from limits     import *
from error      import *


def compare(op: Bin, left: int, right: int) -> bool:
    if op == Bin.lt:
        return left < right

    if op == Bin.gt:
        return left > right

    if op == Bin.le:
        return left <= right

    if op == Bin.ge:
        return left >= right

    if op == Bin.eq:
        return left == right

    if op == Bin.ne:
        return left != right

    raise AssertionError()


class Arith:
    def int_bits(self, val_type: IntValType) -> int:
        return val_type.size * CHAR_BIT_SIZE

    def int_min(self, val_type: IntValType) -> int:
        if not val_type.signed:
            return 0

        return -(1 << (self.int_bits(val_type) - 1))

    def int_max(self, val_type: IntValType) -> int:
        if not val_type.signed:
            return (1 << self.int_bits(val_type)) - 1

        return (1 << (self.int_bits(val_type) - 1)) - 1

    def int_wrap(self, val: int, val_type: IntValType) -> int:
        bits = self.int_bits(val_type)
        val %= 1 << bits

        if val > self.int_max(val_type):
            val -= 1 << bits

        return val

    def int_result(self,
                   val: int,
                   val_type: IntValType) -> Error | IntVal:
        if not val_type.signed:
            return IntVal(self.int_wrap(val, val_type), val_type)

        if not (self.int_min(val_type) <= val <= self.int_max(val_type)):
            bits = self.int_bits(val_type)
            label = f"the result {val} does not fit a {bits}-bit signed " \
                    f"integer"

            return Error(ErrorCode.E044, label)

        return IntVal(val, val_type)

    def int_promote(self, val_type: ValType) -> IntValType:
        int_type = default_int_type()

        if isinstance(val_type, BoolValType):
            return int_type

        assert isinstance(val_type, IntValType)

        if val_type.size < int_type.size:
            return int_type

        return val_type

    def div_trunc(self, left: int, right: int) -> int:
        quot = abs(left) // abs(right)

        if (left < 0) != (right < 0):
            return -quot

        return quot

    def una_int(self, op: UnaPre, val: IntVal) -> Error | IntVal:
        if op == UnaPre.pos:
            return val

        if op == UnaPre.neg:
            return self.int_result(-val.val, val.val_type)

        if op == UnaPre.bit_neg:
            val_type = val.val_type
            return IntVal(self.int_wrap(~val.val, val_type), val_type)

        raise AssertionError()

    def bin_int_rel(self,
                    op: Bin,
                    left: IntVal,
                    right: IntVal) -> IntVal:
        val = int(compare(op, left.val, right.val))
        return IntVal(val, default_int_type())

    def bin_int_shift(self,
                      op: Bin,
                      left: IntVal,
                      right: IntVal) -> Error | IntVal:
        val_type = left.val_type

        if right.val < 0:
            label = f"shift by a negative amount ({right.val})"
            return Error(ErrorCode.E045, label)

        if right.val >= self.int_bits(val_type):
            bits = self.int_bits(val_type)
            label = f"shift by {right.val}, but the value has only {bits} " \
                    f"bits"

            return Error(ErrorCode.E045, label)

        if op == Bin.shr:
            return IntVal(left.val >> right.val, val_type)

        if val_type.signed and left.val < 0:
            label = f"left shift of a negative value ({left.val})"
            return Error(ErrorCode.E045, label)

        return self.int_result(left.val << right.val, val_type)

    def bin_int(self,
                op: Bin,
                left: IntVal,
                right: IntVal) -> Error | IntVal:
        if op in BIN_REL:
            return self.bin_int_rel(op, left, right)

        if op == Bin.shl or op == Bin.shr:
            return self.bin_int_shift(op, left, right)

        assert val_type_eq(left.val_type, right.val_type)
        val_type = left.val_type

        if op == Bin.add:
            val = left.val + right.val

        elif op == Bin.sub:
            val = left.val - right.val

        elif op == Bin.mul:
            val = left.val * right.val

        elif op == Bin.div or op == Bin.mod:
            if right.val == 0:
                return Error(ErrorCode.E046)

            quot = self.int_result(
                self.div_trunc(left.val, right.val), val_type
            )

            if isinstance(quot, Error) or op == Bin.div:
                return quot

            val = left.val - quot.val * right.val

        elif op == Bin.bit_and:
            val = left.val & right.val

        elif op == Bin.bit_or:
            val = left.val | right.val

        else:
            assert op == Bin.bit_xor
            val = left.val ^ right.val

        return self.int_result(val, val_type)

    def is_true(self, val: RVal) -> bool:
        if isinstance(val, BoolVal):
            return val.val

        if isinstance(val, IntVal):
            return val.val != 0

        if isinstance(val, PtrVal):
            return val.val is not None

        raise AssertionError()

    def to_bool(self, val: RVal) -> BoolVal:
        return BoolVal(self.is_true(val))

    def to_int(self, val: RVal, new_type: IntValType) -> IntVal:
        if isinstance(val, BoolVal):
            return IntVal(int(val.val), new_type)

        assert isinstance(val, IntVal)
        return IntVal(self.int_wrap(val.val, new_type), new_type)
