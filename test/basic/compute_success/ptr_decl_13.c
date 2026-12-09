int foo( int *x ) {
    assert( x != nullptr );

    assert( *x == 0 );
    *x = 1;
    assert( *x == 1 );

    return 3;
}

int main() {
    int x = 0;

    assert( 3 == foo( &x ) );
    assert( 1 == x );

    return 0;
}
