int main() {
    int x = 0;
    int * const y = &x;

    assert( *y == 0  );
    assert(  y == &x );

    *y = 1;

    assert( *y == 1 );
    assert(  x == 1 );

    return 0;
}
