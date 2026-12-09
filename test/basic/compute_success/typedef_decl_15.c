int foo( int x, float y ) {
    return 3;
}

int main() {
    typedef int ( *fun )( int x, float y );

    fun x = foo;

    assert(
        _Generic( x,
            fun: 1,
            default: 0
        )
    );

    assert(
        _Generic( x,
            int ( * )( int, float ): 1,
            default: 0
        )
    );

    assert(
        _Generic( ( typeof( x ) ){},
            fun: 1,
            default: 0
        )
    );

    assert(
        _Generic( ( typeof( x ) ){},
            int ( * )( int, float ): 1,
            default: 0
        )
    );

    assert( sizeof( x ) == sizeof( fun ) );
    static_assert( sizeof( x ) == sizeof( fun ) );

    assert( sizeof( typeof( x ) ) == sizeof( fun ) );
    static_assert( sizeof( typeof( x ) ) == sizeof( fun ) );

    assert( sizeof( x ) == sizeof( int ( * )( int, float ) ) );
    static_assert( sizeof( x ) == sizeof( int ( * )( int, float ) ) );

    assert( sizeof( typeof( x ) ) == sizeof( int ( * )( int, float ) ) );
    static_assert( sizeof( typeof( x ) ) == sizeof( int ( * )( int, float ) ) );

    return 0;
}
