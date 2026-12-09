int main() {
    typedef int X[ 1 ];

    X x = { 0 };

    assert(
        _Generic( x,
            int *: 1,
            default: 0
        )
    );

    assert(
        _Generic( ( typeof( x ) ){},
            int *: 1,
            default: 0
        )
    );

    assert( sizeof( x ) == sizeof( X ) );
    static_assert( sizeof( x ) == sizeof( X ) );

    assert( sizeof( typeof( x ) ) == sizeof( X ) );
    static_assert( sizeof( typeof( x ) ) == sizeof( X ) );

    assert( sizeof( x ) == sizeof( int[ 1 ] ) );
    static_assert( sizeof( x ) == sizeof( int[ 1 ] ) );

    assert( sizeof( typeof( x ) ) == sizeof( int[ 1 ] ) );
    static_assert( sizeof( typeof( x ) ) == sizeof( int[ 1 ] ) );

    return 0;
}
