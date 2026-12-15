int main() {
    const int x = 0;

    assert( x == 0 );

    const int y = x;

    assert( x == 0 );
    assert( y == 0 );

    int z = x;

    assert( x == 0 );
    assert( y == 0 );
    assert( z == 0 );

    z = 1;

    assert( x == 0 );
    assert( y == 0 );
    assert( z == 1 );

    return 0;
}
