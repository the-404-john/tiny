int foo( int, int ) {
    return 3;
}

int main() {
    int ( *x )( int, int ) = foo,
           y = 0,
          *z = nullptr;

    assert( x == foo );
    assert( y == 0 );
    assert( z == nullptr );

    assert( 3 == foo( 0, 1 ) );
    assert( 3 == x( 0, 1 ) );

    return 0;
}
