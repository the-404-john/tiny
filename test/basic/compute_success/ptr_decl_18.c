int foo( const int * restrict from, int * restrict to ) {
    *to = *from;

    return 3;
}

int main() {
    int x = 0;
    int y = 1;

    assert( 3 == foo( &x, &y ) );
    assert( 0 == x );
    assert( 0 == y );

    return 0;
}
