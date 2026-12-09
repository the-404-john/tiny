int foo( int x, ... ) {
    return 3;
}

int main() {
    assert( 3 == foo( 0 ) );
    assert( 3 == foo( 0, 1 ) );
    assert( 3 == foo( 0, 1, 2 ) );
    assert( 3 == foo( 0, 1, 2, 3 ) );
    assert( 3 == foo( 0, 1, 2, 3, 4 ) );

    return 0;
}
