typedef int X;

static_assert( sizeof( int ) == sizeof( X ) );

int main() {
    typedef float X;

    X x = 0.1f;

    assert(
        _Generic( x,
            float: 1,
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
            float: 1,
            default: 0
        )
    );

    assert(
        _Generic( ( typeof( x ) ){},
            X: 1,
            default: 0
        )
    );

    assert( sizeof( x ) == sizeof( X ) );
    static_assert( sizeof( x ) == sizeof( X ) );

    assert( sizeof( typeof( x ) ) == sizeof( X ) );
    static_assert( sizeof( typeof( x ) ) == sizeof( X ) );

    assert( sizeof( x ) == sizeof( float ) );
    static_assert( sizeof( x ) == sizeof( float ) );

    assert( sizeof( typeof( x ) ) == sizeof( float ) );
    static_assert( sizeof( typeof( x ) ) == sizeof( float ) );

    return 0;
}

static_assert( sizeof( int ) == sizeof( X ) );
