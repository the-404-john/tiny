int foo( int x, int y, int arr[ x ][ y ] ) {
    assert( arr[ 0 ][ 0 ] != 0 );
    assert( arr[ 0 ][ 1 ] != 0 );

    arr[ 0 ][ 0 ] = 0;
    arr[ 0 ][ 1 ] = 0;

    assert( arr[ 0 ][ 0 ] == 0 );
    assert( arr[ 0 ][ 1 ] == 0 );

    return 3;
}

int main() {
    int arr_01[ 2 ][ 2 ] = {
        { 1, 2 },
        { 3, 4 }
    };

    assert( arr_01[ 0 ][ 0 ] == 1 );
    assert( arr_01[ 0 ][ 1 ] == 2 );

    assert( arr_01[ 1 ][ 0 ] == 3 );
    assert( arr_01[ 1 ][ 1 ] == 4 );

    assert( 3 == foo( 2, 2, arr_01 ) );

    assert( arr_01[ 0 ][ 0 ] == 0 );
    assert( arr_01[ 0 ][ 1 ] == 0 );

    assert( arr_01[ 1 ][ 0 ] == 3 );
    assert( arr_01[ 1 ][ 1 ] == 4 );

    return 0;
}
