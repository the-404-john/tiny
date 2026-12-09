struct Tmp {
    int x;
    int y;
};

int main() {
    typedef struct Tmp X;

    X x = { .x = 0, .y = 1 };

    assert(
        _Generic( x,
            struct Tmp: 1,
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
            struct Tmp: 1,
            default: 0
        )
    );

    assert(
        _Generic( ( typeof( x ) ){},
            X: 1,
            default: 0
        )
    );

    assert( sizeof( x ) == sizeof( struct Tmp ) );
    static_assert( sizeof( x ) == sizeof( struct Tmp ) );

    assert( sizeof( typeof( x ) ) == sizeof( struct Tmp ) );
    static_assert( sizeof( typeof( x ) ) == sizeof( struct Tmp ) );

    assert( sizeof( X ) == sizeof( struct Tmp ) );
    static_assert( sizeof( X ) == sizeof( struct Tmp ) );

    assert( sizeof( typeof( X ) ) == sizeof( struct Tmp ) );
    static_assert( sizeof( typeof( X ) ) == sizeof( struct Tmp ) );

    return 0;
}
