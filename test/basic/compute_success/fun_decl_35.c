int foo( int * restrict x, const int * restrict y ) {
    assert( x != nullptr );
    assert( y != nullptr );

    assert( *x == 0 );
    assert( *y == 1 );

    *x = *y;

    assert( *x == 1 );
    assert( *y == 1 );

    return 3;
}

int main() {
    int x = 0;
    int y = 1;

    assert( x == 0 );
    assert( y == 1 );

    assert( 3 == foo( &x, &y ) );

    assert( x == 1 );
    assert( y == 1 );

    return 0;
}
