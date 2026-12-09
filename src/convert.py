from value  import *
from memory import *
from limits import *
from error  import *


CHAR_MAX_PLUS_ONE = 1 << CHAR_BIT_SIZE


class Convert:
    def __init__(self) -> None:
        pass

    def mem_create(self, raw: int, val_type: ValType) -> MemBlock:
        assert 0 <= raw < (1 << (CHAR_BIT_SIZE * val_type.size))

        block = MemBlock(val_type)

        for byte_idx in range(val_type.size):
            block.set(byte_idx, raw % CHAR_MAX_PLUS_ONE)
            raw //= CHAR_MAX_PLUS_ONE

        return block

    def to_mem_bool(self, val: BoolVal) -> MemBlock:
        raw = 1 if val.val else 0

        return self.mem_create(raw, val.val_type)

    def to_mem_int(self, val: IntVal) -> MemBlock:
        size = val.val_type.size
        raw = val.val % (1 << (size * CHAR_BIT_SIZE))

        return self.mem_create(raw, val.val_type)

    def to_mem_ptr(self, val: PtrVal) -> MemBlock:
        assert isinstance(val.val_type, PtrValType)

        block = MemBlock(val.val_type)

        for byte_idx in range(val.val_type.size):
            if val.val is None:
                byte = 0
            else:
                ptr_block, ptr_offset = val.val
                byte = PtrByte(ptr_block, ptr_offset, byte_idx)

            block.set(byte_idx, byte)

        return block

    def to_mem_arr(self, val: ArrVal) -> MemBlock:
        block = MemBlock(val.val_type)
        base_type = val.val_type.base_type

        for (idx, sub_val) in enumerate(val.val):
            if sub_val is None:
                continue

            byte_idx = idx * base_type.size
            block.set_sub_mem(byte_idx, self.to_mem(sub_val))

        return block

    def to_mem_enum(self, val: EnumVal) -> MemBlock:
        size = val.val_type.size
        raw = val.val % (1 << (size * CHAR_BIT_SIZE))

        return self.mem_create(raw, val.val_type)

    def to_mem_struct(self, val: StructVal) -> MemBlock:
        block = MemBlock(val.val_type)

        for byte_idx in range(block.size()):
            block.poison(byte_idx)

        members = val.val_type.members

        for (iden, sub_val) in val.val.items():
            if sub_val is None:
                continue

            byte_idx = members[iden].byte_idx
            block.set_sub_mem(byte_idx, self.to_mem(sub_val))

        return block

    def to_mem(self, val: Val) -> MemBlock:
        if isinstance(val, BoolVal):
            return self.to_mem_bool(val)

        if isinstance(val, IntVal):
            return self.to_mem_int(val)

        if isinstance(val, PtrVal):
            return self.to_mem_ptr(val)

        if isinstance(val, ArrVal):
            return self.to_mem_arr(val)

        if isinstance(val, StructVal):
            return self.to_mem_struct(val)

        assert False

    def raw_create(self, block: MemBlock) -> Error | int:
        raw = 0
        val_type = block.val_type

        for byte_idx in range(val_type.size - 1, -1, -1):
            byte = block.get(byte_idx)

            if isinstance(byte, Error):
                return byte

            raw = raw * CHAR_MAX_PLUS_ONE + byte

        return raw

    def raw_signed(self, raw: int, size: int) -> int:
        bits = size * CHAR_BIT_SIZE

        if raw >= 1 << (bits - 1):
            return raw - (1 << bits)

        return raw

    def to_val_bool(self, block: MemBlock) -> Error | Val:
        raw = self.raw_create(block)

        if isinstance(raw, Error):
            return raw

        return BoolVal(raw == 1)

    def to_val_int(self, block: MemBlock) -> Error | Val:
        raw = self.raw_create(block)

        if isinstance(raw, Error):
            return raw

        val_type = block.val_type

        if val_type.signed:
            raw = self.raw_signed(raw, val_type.size)

        return IntVal(raw, val_type)

    def to_val_ptr(self, block: MemBlock) -> Error | Val:
        fst_byte = block.get(0)

        if isinstance(fst_byte, Error):
            return fst_byte

        val = None

        if isinstance(fst_byte, PtrByte):
            val = (fst_byte.block, fst_byte.offset)

        return PtrVal(val, block.val_type)

    def to_val_sub(self,
                   block: MemBlock,
                   byte_idx: int,
                   val_type: ValType) -> Error | Val | None:
        if isinstance(val_type, SCALAR_VAL_TYPES) and \
           block.is_uninit(byte_idx, val_type):
            return None

        sub_block = block.get_sub_mem(byte_idx, val_type)

        if isinstance(sub_block, Error):
            return sub_block

        return self.to_val(sub_block)

    def to_val_arr(self, block: MemBlock) -> Error | Val:
        val_type = block.val_type
        base_type = val_type.base_type

        val = []

        for idx in range(val_type.length):
            byte_idx = idx * base_type.size
            sub_val = self.to_val_sub(block, byte_idx, base_type)

            if isinstance(sub_val, Error):
                return sub_val

            val.append(sub_val)

        return ArrVal(val, val_type)

    def to_val_enum(self, block: MemBlock) -> Error | Val:
        raw = self.raw_create(block)

        if isinstance(raw, Error):
            return raw

        if DEFAULT_INT_SIGNEDNESS == Sign.signed:
            raw = self.raw_signed(raw, DEFAULT_INT_SIZE[Int.int])

        return IntVal(raw, default_int_type())

    def to_val_struct(self, block: MemBlock) -> Error | Val:
        val = dict()
        val_type = block.val_type

        for (iden, member) in val_type.members.items():
            byte_idx, base_type = member.byte_idx, member.val_type
            sub_val = self.to_val_sub(block, byte_idx, base_type)

            if isinstance(sub_val, Error):
                return sub_val

            val[iden] = sub_val

        return StructVal(val, block.val_type)

    def to_val(self, block: MemBlock) -> Error | Val:
        val_type = block.val_type

        if isinstance(val_type, BoolValType):
            return self.to_val_bool(block)

        if isinstance(val_type, IntValType):
            return self.to_val_int(block)

        if isinstance(val_type, PtrValType):
            return self.to_val_ptr(block)

        if isinstance(val_type, ArrValType):
            return self.to_val_arr(block)

        if isinstance(val_type, EnumValType):
            return self.to_val_enum(block)

        if isinstance(val_type, StructValType):
            return self.to_val_struct(block)

        assert False
