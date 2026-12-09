int main() {
    int arr[ 4 ];

    0[ arr ] = 0;
    assert( 0[ arr ] == 0 );

    1[ arr ] = 1;
    assert( 1[ arr ] == 1 );

    2[ arr ] = 2;
    assert( 2[ arr ] == 2 );

    3[ arr ] = 3;
    assert( 3[ arr ] == 3 );

    3[ arr ] = 0;
    assert( 3[ arr ] == 0 );

    2[ arr ] = 1;
    assert( 2[ arr ] == 1 );

    1[ arr ] = 2;
    assert( 1[ arr ] == 2 );

    0[ arr ] = 3;
    assert( 0[ arr ] == 3 );

    assert( 3[ arr ] == 0 );
    assert( 2[ arr ] == 1 );
    assert( 1[ arr ] == 2 );
    assert( 0[ arr ] == 3 );

    assert( 0[ arr ] == 3 );
    assert( 0[ arr ] == 3 );

    return 0;
}
