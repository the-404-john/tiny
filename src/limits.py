from __future__ import annotations

from nodes import Int, Sign


CHAR_BIT_SIZE = 8

PTR_SIZE = 8

DEFAULT_INT_SIZE = {
    Int.char:      1,
    Int.short:     2,
    Int.int:       4,
    Int.long:      8,
    Int.long_long: 8
}

DEFAULT_INT_SIGNEDNESS = Sign.signed

assert DEFAULT_INT_SIZE[Int.char]  <= DEFAULT_INT_SIZE[Int.short]
assert DEFAULT_INT_SIZE[Int.short] <= DEFAULT_INT_SIZE[Int.int]
assert DEFAULT_INT_SIZE[Int.int]   <= DEFAULT_INT_SIZE[Int.long]
assert DEFAULT_INT_SIZE[Int.long]  <= DEFAULT_INT_SIZE[Int.long_long]

assert DEFAULT_INT_SIZE[Int.long_long] == PTR_SIZE
