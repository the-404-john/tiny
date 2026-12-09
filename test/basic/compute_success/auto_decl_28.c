int main() {
    int x[ 2 ] = { 0, 1 };
    auto y = x;

    assert( y == x );

    assert(
        _Generic( ( y ),
            typeof( int * ): 1,
            default: 0
        )
    );

    assert( 0 == *y );
    assert( 1 == *( y + 1 ) );

    return 0;
}
