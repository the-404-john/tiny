typedef int X( int, int );

X foo;

int foo( int, int ) {
    return 3;
}

int main() {
    X *x = foo;

    assert( 3 == x( 0, 1 ) );
    assert( 3 == foo( 0, 1 ) );

    assert(
        _Generic( x,
            X *: 1,
            default: 0
        )
    );

    assert(
        _Generic( foo,
            X *: 1,
            default: 0
        )
    );

    assert(
        _Generic( x,
            int ( * )( int, int ): 1,
            default: 0
        )
    );

    assert(
        _Generic( foo,
            int ( * )( int, int ): 1,
            default: 0
        )
    );

    assert(
        _Generic( ( typeof( x ) ){},
            X *: 1,
            default: 0
        )
    );

    assert( sizeof( x ) == sizeof( X * ) );
    static_assert( sizeof( x ) == sizeof( X * ) );

    assert( sizeof( typeof( x ) ) == sizeof( X * ) );
    static_assert( sizeof( typeof( x ) ) == sizeof( X * ) );

    assert( sizeof( x ) == sizeof( int ( * )( int, int ) ) );
    static_assert( sizeof( x ) == sizeof( int ( * )( int, int ) ) );

    assert( sizeof( typeof( x ) ) == sizeof( int ( * )( int, int ) ) );
    static_assert( sizeof( typeof( x ) ) == sizeof( int ( * )( int, int ) ) );


    return 0;
}
