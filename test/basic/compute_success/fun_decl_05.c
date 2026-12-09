int foo( int *ptr ) {
    assert( ptr != nullptr );

    int x;

    x = *ptr;

    assert( 0 == x );
    assert( 0 == *ptr );

    x = 2;

    assert( 2 == x );
    assert( 0 == *ptr );

    *ptr = 1;

    assert( 2 == x );
    assert( 1 == *ptr );

    return 3;
}

int main() {
    int x = 0;

    assert( 0 == x );
    assert( 3 == foo( &x ) );
    assert( 1 == x );

    return 0;
}
