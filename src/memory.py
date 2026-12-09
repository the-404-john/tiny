from enum   import Enum

from value_type import *
from limits     import *
from error      import *


class Flag(Enum):
    uninit = 0x00
    init   = 0x01
    poison = 0x02


class PtrByte:
    def __init__(self,
                 block: MemBlock,
                 offset: int,
                 byte_idx: int) -> None:
        self.block = block
        self.offset = offset
        self.byte_idx = byte_idx


Byte = int | PtrByte


class Bytes:
    def __init__(self, size: int) -> None:
        self.data: list[Byte] = [0 for _ in range(size)]
        self.meta: list[Flag] = [Flag.uninit for _ in range(size)]

    def size(self) -> int:
        return len(self.data)

    def get(self, byte_idx: int) -> Error | Byte:
        if self.meta[byte_idx] != Flag.init:
            return Error()

        return self.data[byte_idx]

    def get_meta(self, byte_idx: int) -> Flag:
        return self.meta[byte_idx]

    def copy_bytes(self, offset: int, size: int) -> Bytes:
        bytes = Bytes(size)

        bytes.data = self.data[offset:offset + size]
        bytes.meta = self.meta[offset:offset + size]

        return bytes

    def set(self, byte_idx: int, byte: Byte) -> None:
        self.data[byte_idx] = byte
        self.meta[byte_idx] = Flag.init

    def set_meta(self, byte_idx: int, flag: Flag) -> None:
        self.meta[byte_idx] = flag

    def set_bytes(self, offset: int, bytes: Bytes) -> None:
        self.data[offset:offset + bytes.size()] = bytes.data
        self.meta[offset:offset + bytes.size()] = bytes.meta


class MemBlock:
    def __init__(self, val_type: ValType) -> None:
        self.is_alive = True
        self.val_type = val_type

        self.bytes = Bytes(self.val_type.size)

    def is_valid_range(self, byte_idx: int, size: int) -> bool:
        return 0 <= byte_idx and byte_idx + size <= self.size()

    def is_valid_type(self,
                      byte_idx: int,
                      sub_val_type: ValType) -> bool:
        return val_type_contains(self.val_type, byte_idx, sub_val_type)

    def is_uninit(self, byte_idx: int, val_type: ValType) -> bool:
        for offset in range(val_type.size):
            if self.bytes.get_meta(byte_idx + offset) == Flag.init:
                return False

        return True

    def size(self) -> int:
        return self.val_type.size

    def kill(self) -> None:
        self.is_alive = False

    def poison(self, byte_idx: int) -> None:
        self.bytes.set_meta(byte_idx, Flag.poison)

    def get(self, byte_idx: int) -> Error | Byte:
        if not self.is_alive:
            return Error()

        if not self.is_valid_range(byte_idx, 1):
            return Error()

        return self.bytes.get(byte_idx)

    def get_sub_mem(self,
                    byte_idx: int,
                    val_type: ValType) -> Error | MemBlock:
        if not self.is_alive:
            return Error()

        if not self.is_valid_range(byte_idx, val_type.size):
            return Error()

        if not self.is_valid_type(byte_idx, val_type):
            return Error()

        block = MemBlock(val_type)
        block.bytes = self.bytes.copy_bytes(byte_idx, val_type.size)

        return block

    def set(self, byte_idx: int, byte: Byte) -> Error | None:
        if not self.is_alive:
            return Error()

        if not self.is_valid_range(byte_idx, 1):
            return Error()

        self.bytes.set(byte_idx, byte)

    def set_sub_mem(self,
                    byte_idx: int,
                    block: MemBlock) -> Error | None:
        if not self.is_alive:
            return Error()

        if not self.is_valid_range(byte_idx, block.val_type.size):
            return Error()

        if not self.is_valid_type(byte_idx, block.val_type):
            return Error()

        self.bytes.set_bytes(byte_idx, block.bytes)
