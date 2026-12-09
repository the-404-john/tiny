int main() {
    int arr[ 4 ];

    arr[ 0 ] = 0;
    assert( arr[ 0 ] == 0 );

    arr[ 1 ] = 1;
    assert( arr[ 1 ] == 1 );

    arr[ 2 ] = 2;
    assert( arr[ 2 ] == 2 );

    arr[ 3 ] = 3;
    assert( arr[ 3 ] == 3 );

    arr[ 3 ] = 0;
    assert( arr[ 3 ] == 0 );

    arr[ 2 ] = 1;
    assert( arr[ 2 ] == 1 );

    arr[ 1 ] = 2;
    assert( arr[ 1 ] == 2 );

    arr[ 0 ] = 3;
    assert( arr[ 0 ] == 3 );

    assert( arr[ 3 ] == 0 );
    assert( arr[ 2 ] == 1 );
    assert( arr[ 1 ] == 2 );
    assert( arr[ 0 ] == 3 );

    assert( arr[ 0 ] == 3 );
    assert( arr[ 0 ] == 3 );

    return 0;
}
