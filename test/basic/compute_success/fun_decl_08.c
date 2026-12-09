int foo( int *ptr ) {
    assert( ptr[ 0 ] == 1 );
    assert( ptr[ 1 ] == 2 );

    ptr[ 0 ] = 3;

    assert( ptr[ 0 ] == 3 );
    assert( ptr[ 1 ] == 2 );

    return 3;
}

int main() {
    int arr[ 2 ] = { 1, 2 };

    assert( arr[ 0 ] == 1 );
    assert( arr[ 1 ] == 2 );

    assert( 3 == foo( arr ) );

    assert( arr[ 0 ] == 3 );
    assert( arr[ 1 ] == 2 );

    return 0;
}
