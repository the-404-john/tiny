int foo( int **ptr ) {
    assert( **ptr == 0 );

    **ptr = 1;

    assert( **ptr == 1 );

    return 3;
}

int main() {
    int x_01 = 0;
    int *y_01 = &x_01;

    assert( x_01 == 0 );

    assert(  y_01 == &x_01 );
    assert( *y_01 == 0 );

    assert( 3 == foo( &y_01 ) );

    assert( x_01 == 1 );

    assert(  y_01 == &x_01 );
    assert( *y_01 == 1 );

    int x_02 = 0;
    int *y_02 = &x_02;

    int **z_02 = &y_02;

    assert( x_02 == 0 );

    assert(  y_02 == &x_02 );
    assert( *y_02 == 0 );

    assert( z_02 == &y_02 );

    assert( 3 == foo( z_02 ) );

    assert( x_02 == 1 );

    assert(  y_02 == &x_02 );
    assert( *y_02 == 1 );

    assert( z_02 == &y_02 );

    return 0;
}
