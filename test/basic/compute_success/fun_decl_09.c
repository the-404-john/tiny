int foo( int arr[ 2 ] ) {
    assert( arr[ 0 ] == 1 );

    arr[ 0 ] = 3;

    assert( arr[ 0 ] == 3 );

    return 3;
}

int main() {
    int arr_01[ 2 ] = { 1, 2 };

    assert( arr_01[ 0 ] == 1 );
    assert( arr_01[ 1 ] == 2 );

    assert( 3 == foo( arr_01 ) );

    assert( arr_01[ 0 ] == 3 );
    assert( arr_01[ 1 ] == 2 );

    int arr_02[ 3 ] = { 1, 2, 3 };

    assert( arr_02[ 0 ] == 1 );
    assert( arr_02[ 1 ] == 2 );
    assert( arr_02[ 2 ] == 3 );

    assert( 3 == foo( arr_02 ) );

    assert( arr_02[ 0 ] == 3 );
    assert( arr_02[ 1 ] == 2 );
    assert( arr_02[ 2 ] == 3 );

    int arr_03[ 1 ] = { 1 };

    assert( arr_03[ 0 ] == 1 );

    assert( 3 == foo( arr_03 ) );

    assert( arr_03[ 0 ] == 3 );

    return 0;
}
