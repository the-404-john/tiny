int main() {
    unsigned x = 0;
    unsigned y = 0;
    unsigned z = 1;

    assert( !( x != 0 ) );
    assert( !( x != x ) );

    assert( !( x != y ) );
    assert( !( y != x ) );

    assert( x != 1 );
    assert( 1 != x );

    assert( x != z );
    assert( z != x );

    return 0;
}
