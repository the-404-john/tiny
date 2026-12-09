##
- [ ] Memory leak
- [x] Double free
- [ ] Use after free
- [ ] Access out of bounds
- [x] Freeing a non-heap pointer


( todo: proper realloc, but its hard, because need to test fail)
( dangeling reference or memleak, that i will free datastructure,
but not the data inside )

( todo: reallocarray )

int foo( struct Tmp x ) {
    x.x = nullptr; // no memory leak
}

zero alloc
