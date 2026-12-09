int main() {
    unsigned x = 0;
    unsigned y = 0;
    unsigned z = 1;

    assert( x == 0 );
    assert( x == x );

    assert( x == y );
    assert( y == x );

    assert( !( x == z ) );

    return 0;
}
