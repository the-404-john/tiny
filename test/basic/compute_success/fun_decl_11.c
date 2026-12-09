int foo( int ptr[ static 1 ] ) {
    assert( *ptr == 0 );

    *ptr = 1;

    assert( *ptr == 1 );

    return 3;
}

int main() {
    int x = 0;

    assert( 0 == x );
    assert( 3 == foo( &x ) );
    assert( 1 == x );

    int y = 0;
    int *z = &y;

    assert( 0 == y );
    assert( 3 == foo( z ) );
    assert( 1 == y );

    int arr[ 2 ] = { 0, 1 };

    assert( 0 == arr[ 0 ] );
    assert( 3 == foo( arr ) );
    assert( 1 == arr[ 0 ] );

    return 0;
}
