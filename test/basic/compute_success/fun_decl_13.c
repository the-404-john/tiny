int foo( int **ptr ) {
    assert(  ptr != nullptr );
    assert( *ptr != nullptr );

    *ptr = nullptr;

    assert(  ptr != nullptr );
    assert( *ptr == nullptr );

    return 3;
}

int main() {
    int x;
    int *y_01 = &x;

    assert( y_01 == &x );
    assert( 3 == foo( &y_01 ) );
    assert( y_01 != &x );

    assert( y_01 == nullptr );

    int *y_02 = &x;
    int **z_02 = &y_02;

    assert( y_02 == &x );
    assert( z_02 == &y_02 );

    assert( 3 == foo( &y_02 ) );

    assert( y_02 != &x );
    assert( z_02 == &y_02 );

    assert( y_02 == nullptr );

    return 0;
}
