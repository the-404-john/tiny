int foo( int x, int arr[ static 1 ][ x ] ) {
    assert( arr[ 0 ][ 0 ] != 0 );
    assert( arr[ 0 ][ 1 ] != 0 );

    arr[ 0 ][ 0 ] = 0;
    arr[ 0 ][ 1 ] = 0;

    assert( arr[ 0 ][ 0 ] == 0 );
    assert( arr[ 0 ][ 1 ] == 0 );

    return 3;
}

int main() {
    int arr_01[ 1 ][ 2 ] = {
        { 1, 2 }
    };

    assert( arr_01[ 0 ][ 0 ] == 1 );
    assert( arr_01[ 0 ][ 1 ] == 2 );

    assert( 3 == foo( 2, arr_01 ) );

    assert( arr_01[ 0 ][ 0 ] == 0 );
    assert( arr_01[ 0 ][ 1 ] == 0 );

    return 0;
}
