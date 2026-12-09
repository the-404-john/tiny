int main() {
    int x = 0;
    auto const y = &x;

    assert(  y == &x );
    assert( *y ==  0 );

    assert(
        _Generic( ( y ),
            typeof( int * ): 1,
            default: 0
        )
    );

    assert(
        _Generic( ( *y ),
            typeof( int ): 1,
            default: 0
        )
    );

    return 0;
}
