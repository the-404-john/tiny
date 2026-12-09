int foo( int x, int y ) {
    return 3;
}

int bar( int x, int y ) {
    return 0;
}

int main() {
    assert( 3 == foo( 0, 0 ) );
    assert( 0 == bar( 0, 0 ) );

    assert( 3 == foo( 0, 1 ) );
    assert( 0 == bar( 0, 1 ) );

    assert( 3 == foo( 1, 0 ) );
    assert( 0 == bar( 1, 0 ) );

    assert( 3 == foo(  1,  1 ) );
    assert( 3 == foo( -1,  1 ) );
    assert( 3 == foo(  1, -1 ) );

    assert( 0 == bar(  1,  1 ) );
    assert( 0 == bar( -1,  1 ) );
    assert( 0 == bar(  1, -1 ) );

    return 0;
}
