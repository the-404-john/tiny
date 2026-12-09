int main() {
    typedef int X;

    X x = 0;

    assert(
        _Generic( x,
            int: 1,
            default: 0
        )
    );

    assert(
        _Generic( x,
            X: 1,
            default: 0
        )
    );

    assert(
        _Generic( ( typeof( x ) ){},
            int: 1,
            default: 0
        )
    );

    assert(
        _Generic( ( typeof( X ) ){},
            X: 1,
            default: 0
        )
    );

    assert( sizeof( x ) == sizeof( int ) );
    static_assert( sizeof( x ) == sizeof( int ) );

    assert( sizeof( typeof( x ) ) == sizeof( int ) );
    static_assert( sizeof( typeof( x ) ) == sizeof( int ) );

    assert( sizeof( X ) == sizeof( int ) );
    static_assert( sizeof( X ) == sizeof( int ) );

    assert( sizeof( typeof( X ) ) == sizeof( int ) );
    static_assert( sizeof( typeof( X ) ) == sizeof( int ) );

    return 0;
}
