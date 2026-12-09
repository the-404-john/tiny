int foo( int x, int arr[ x ] ) {
    assert( arr[ 0 ] == 1 );

    arr[ 0 ] = 0;

    assert( arr[ 0 ] == 0 );

    return 3;
}

int main() {
    int arr_01[ 2 ] = { 1, 2 };

    assert( arr_01[ 0 ] == 1 );
    assert( arr_01[ 1 ] == 2 );

    assert( 3 == foo( 2, arr_01 ) );

    assert( arr_01[ 0 ] == 0 );
    assert( arr_01[ 1 ] == 2 );

    return 0;
}
