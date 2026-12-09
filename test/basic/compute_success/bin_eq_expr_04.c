int main() {
    int x[ 3 ];
    int y[ 3 ];

    assert( x + 0 == x + 0 );
    assert( 0 + x == x + 0 );
    assert( x + 0 == 0 + x );
    assert( 0 + x == 0 + x );

    assert( x + 3 == x + 3 );
    assert( 3 + x == x + 3 );
    assert( x + 3 == 3 + x );
    assert( 3 + x == 3 + x );

    assert( !( x + 0 == x + 3 ) );
    assert( !( x + 3 == x + 0 ) );

    assert( !( y + 0 == x + 0 ) );
    assert( !( x + 0 == y + 0 ) );

    assert( !( y + 3 == x + 3 ) );
    assert( !( x + 3 == y + 3 ) );

    assert( !( x == nullptr ) );
    assert( !( y == nullptr ) );

    assert( !( nullptr == x ) );
    assert( !( nullptr == y ) );

    return 0;
}
