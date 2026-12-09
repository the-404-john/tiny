int main() {
    typedef int* X;

    int x = 0;
    X y = &x;

    assert(  y == &x );
    assert( *y == 0  );

    assert(
        _Generic( y,
            int *: 1,
            default: 0
        )
    );

    assert(
        _Generic( y,
            X: 1,
            default: 0
        )
    );

    assert(
        _Generic( ( typeof( y ) ){},
            int *: 1,
            default: 0
        )
    );

    assert(
        _Generic( ( typeof( y ) ){},
            X: 1,
            default: 0
        )
    );

    assert( sizeof( y ) == sizeof( X ) );
    static_assert( sizeof( y ) == sizeof( X ) );

    assert( sizeof( typeof( y ) ) == sizeof( X ) );
    static_assert( sizeof( typeof( y ) ) == sizeof( X ) );

    assert( sizeof( y ) == sizeof( int * ) );
    static_assert( sizeof( y ) == sizeof( int * ) );

    assert( sizeof( typeof( y ) ) == sizeof( int * ) );
    static_assert( sizeof( typeof( y ) ) == sizeof( int * ) );

    return 0;
}
