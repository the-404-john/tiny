int main() {
    int  a[ 2 ] = { [ 1 ] = 0, [ 0 ] = 1 },
        *b = a;

    assert( a[ 0 ] == 1 );
    assert( a[ 1 ] == 0 );

    assert( b == a );

    assert( *( b + 0 ) == a[ 0 ] );
    assert( *( b + 1 ) == a[ 1 ] );

    *( b + 0 ) = 2;
    *( b + 1 ) = 3;

    assert( *( b + 0 ) == a[ 0 ] );
    assert( *( b + 1 ) == a[ 1 ] );

    assert( b == a );

    assert( a[ 0 ] == 2 );
    assert( a[ 1 ] == 3 );

    return 0;
}
