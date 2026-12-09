typedef int A, *B, C[ 2 ];

int main() {
    A x = 0;
    B y = &x;
    C z = { 0, 1 };

    assert(
        _Generic( x,
            int: 1,
            default: 0
        )
    );

    assert(
        _Generic( y,
            int *: 1,
            default: 0
        )
    );

    assert(
        _Generic( z,
            int *: 1,
            default: 0
        )
    );

    assert(
        _Generic( x,
            A: 1,
            default: 0
        )
    );

    assert(
        _Generic( y,
            B: 1,
            default: 0
        )
    );

    assert(
        _Generic( z,
            B: 1,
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
        _Generic( ( typeof( x ) ){},
            A: 1,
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
            B: 1,
            default: 0
        )
    );

    assert(
        _Generic( ( typeof( z ) ){},
            int *: 1,
            default: 0
        )
    );

    assert(
        _Generic( ( typeof( z ) ){},
            B: 1,
            default: 0
        )
    );

    assert( sizeof( x ) == sizeof( A ) );
    static_assert( sizeof( x ) == sizeof( A ) );

    assert( sizeof( x ) == sizeof( int ) );
    static_assert( sizeof( x ) == sizeof( int ) );

    assert( sizeof( typeof( x ) ) == sizeof( A ) );
    static_assert( sizeof( typeof( x ) ) == sizeof( A ) );

    assert( sizeof( typeof( x ) ) == sizeof( int ) );
    static_assert( sizeof( typeof( x ) ) == sizeof( int ) );

    assert( sizeof( y ) == sizeof( B ) );
    static_assert( sizeof( y ) == sizeof( B ) );

    assert( sizeof( y ) == sizeof( int * ) );
    static_assert( sizeof( y ) == sizeof( int * ) );

    assert( sizeof( typeof( y ) ) == sizeof( B ) );
    static_assert( sizeof( typeof( y ) ) == sizeof( B ) );

    assert( sizeof( typeof( y ) ) == sizeof( int * ) );
    static_assert( sizeof( typeof( y ) ) == sizeof( int * ) );

    assert( sizeof( z ) == sizeof( C ) );
    static_assert( sizeof( z ) == sizeof( C ) );

    assert( sizeof( z ) == sizeof( int[ 2 ] ) );
    static_assert( sizeof( z ) == sizeof( int[ 2 ] ) );

    assert( sizeof( typeof( z ) ) == sizeof( C ) );
    static_assert( sizeof( typeof( z ) ) == sizeof( C ) );

    assert( sizeof( typeof( z ) ) == sizeof( int[ 2 ] ) );
    static_assert( sizeof( typeof( z ) ) == sizeof( int[ 2 ] ) );

    return 0;
}
