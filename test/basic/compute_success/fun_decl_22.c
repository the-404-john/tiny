int* foo( int *x ) {
    return x;
}

int main() {
    int x = 0;
    int *y = foo( &x );

    assert(  x == 0 );
    assert( &x == y );

    *y = 1;

    assert(  x == 1 );
    assert( &x == y );

    assert( 1 == *foo( &x ) );

    *foo( &x ) = 2;

    assert(  x == 2 );
    assert( &x == y );

    return 0;
}
