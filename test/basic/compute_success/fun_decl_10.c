int foo( int arr[ 2 ][ 2 ] ) {
    assert( arr[ 0 ][ 0 ] == 1 );
    assert( arr[ 0 ][ 1 ] == 2 );

    arr[ 0 ][ 0 ] = 0;
    arr[ 0 ][ 1 ] = 0;

    assert( arr[ 0 ][ 0 ] == 0 );
    assert( arr[ 0 ][ 1 ] == 0 );

    return 3;
}

int main() {
    int arr_01[ 2 ][ 2 ] = {
        { 1, 2 },
        { 3, 4 },
    };

    assert( arr_01[ 0 ][ 0 ] == 1 );
    assert( arr_01[ 0 ][ 1 ] == 2 );

    assert( arr_01[ 1 ][ 0 ] == 3 );
    assert( arr_01[ 1 ][ 1 ] == 4 );

    assert( 3 == foo( arr_01 ) );

    assert( arr_01[ 0 ][ 0 ] == 0 );
    assert( arr_01[ 0 ][ 1 ] == 0 );

    assert( arr_01[ 1 ][ 0 ] == 3 );
    assert( arr_01[ 1 ][ 1 ] == 4 );

    int arr_02[ 3 ][ 2 ] = {
        { 1,  2 },
        { 3,  4 },
        { 5,  6 },
    };

    assert( arr_02[ 0 ][ 0 ] ==  1 );
    assert( arr_02[ 0 ][ 1 ] ==  2 );

    assert( arr_02[ 1 ][ 0 ] ==  3 );
    assert( arr_02[ 1 ][ 1 ] ==  4 );

    assert( arr_02[ 2 ][ 0 ] ==  5 );
    assert( arr_02[ 2 ][ 1 ] ==  6 );

    assert( 3 == foo( arr_02 ) );

    assert( arr_02[ 0 ][ 0 ] ==  0 );
    assert( arr_02[ 0 ][ 1 ] ==  0 );

    assert( arr_02[ 1 ][ 0 ] ==  3 );
    assert( arr_02[ 1 ][ 1 ] ==  4 );

    assert( arr_02[ 2 ][ 0 ] ==  5 );
    assert( arr_02[ 2 ][ 1 ] ==  6 );

    int arr_03[ 1 ][ 2 ] = {
        { 1, 2 },
    };

    assert( arr_03[ 0 ][ 0 ] ==  1 );
    assert( arr_03[ 0 ][ 1 ] ==  2 );

    assert( 3 == foo( arr_03 ) );

    assert( arr_03[ 0 ][ 0 ] ==  0 );
    assert( arr_03[ 0 ][ 1 ] ==  0 );

    return 0;
}
