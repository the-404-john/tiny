from __future__ import annotations

from copy   import copy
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
            return Error(ErrorCode.E043, "the value was never set")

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
        self.val_type = val_type
        self.bytes = Bytes(self.val_type.size)

        self.root = self

        self.offset = 0
        self.is_alive = True

    def zero_init(self) -> None:
        assert self.root.is_alive

        for idx in range(self.size()):
            self.bytes.set(self.offset + idx, 0)

    def view(self, byte_idx: int, val_type: ValType) -> MemBlock:
        block = copy(self)

        block.val_type = val_type
        block.offset = self.offset + byte_idx

        return block

    def is_valid_range(self, byte_idx: int, size: int) -> bool:
        return 0 <= byte_idx and byte_idx + size <= self.size()

    def is_valid_type(self,
                      byte_idx: int,
                      sub_val_type: ValType) -> bool:
        return val_type_contains(self.val_type, byte_idx, sub_val_type)

    def is_uninit(self, byte_idx: int, val_type: ValType) -> bool:
        for offset in range(val_type.size):
            meta = self.bytes.get_meta(self.offset + byte_idx + offset)

            if meta == Flag.init:
                return False

        return True

    def size(self) -> int:
        return self.val_type.size

    def kill(self) -> None:
        self.root.is_alive = False

    def poison(self, byte_idx: int) -> None:
        self.bytes.set_meta(self.offset + byte_idx, Flag.poison)

    def get(self, byte_idx: int) -> Error | Byte:
        if not self.root.is_alive:
            return Error(ErrorCode.E041, "the object no longer exists")

        if not self.is_valid_range(byte_idx, 1):
            return Error(ErrorCode.E039, "the access is outside of the object")

        return self.bytes.get(self.offset + byte_idx)

    def get_sub_mem(self,
                    byte_idx: int,
                    val_type: ValType) -> Error | MemBlock:
        if not self.root.is_alive:
            return Error(ErrorCode.E041, "the object no longer exists")

        if not self.is_valid_range(byte_idx, val_type.size):
            return Error(ErrorCode.E039, "the access is outside of the object")

        if not self.is_valid_type(byte_idx, val_type):
            label = "the object there has a different type"
            return Error(ErrorCode.E040, label)

        return self.view(byte_idx, val_type)

    def set(self, byte_idx: int, byte: Byte) -> Error | None:
        if not self.root.is_alive:
            return Error(ErrorCode.E041, "the object no longer exists")

        if not self.is_valid_range(byte_idx, 1):
            return Error(ErrorCode.E039, "the access is outside of the object")

        self.bytes.set(self.offset + byte_idx, byte)
        return None

    def set_sub_mem(self,
                    byte_idx: int,
                    block: MemBlock) -> Error | None:
        if not self.root.is_alive:
            return Error(ErrorCode.E041, "the object no longer exists")

        if not self.is_valid_range(byte_idx, block.val_type.size):
            return Error(ErrorCode.E039, "the access is outside of the object")

        if not self.is_valid_type(byte_idx, block.val_type):
            label = "the object there has a different type"
            return Error(ErrorCode.E040, label)

        bytes = block.bytes.copy_bytes(block.offset, block.size())
        self.bytes.set_bytes(self.offset + byte_idx, bytes)

        return None
