int main() {
    int x = 0;
    int y = 1;

    int *z = &x;

    assert( *z == 0  );
    assert(  z == &x );

    *z = 2;

    assert( *z == 2 );
    assert(  x == 2 );

    z = &y;

    assert( *z == 1  );
    assert(  z == &y );

    *z = 3;

    assert( *z == 3 );
    assert(  y == 3 );

    return 0;
}
