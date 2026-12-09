int main() {
    int x = 0;
    auto y = &x;
    auto z = &y;

    assert(  y == &x );
    assert( *y ==  0 );

    assert(   z == &y );
    assert( **z ==  0 );

    assert(
        _Generic( ( y ),
            typeof( int * ): 1,
            default: 0
        )
    );

    assert(
        _Generic( ( z ),
            typeof( int ** ): 1,
            default: 0
        )
    );

    assert(
        _Generic( ( *y ),
            typeof( int ): 1,
            default: 0
        )
    );

    assert(
        _Generic( ( *z ),
            typeof( int * ): 1,
            default: 0
        )
    );

      assert(
        _Generic( ( **z ),
            typeof( int ): 1,
            default: 0
        )
    );

    return 0;
}
