typedef struct Tmp {
    int x;
    int y;
} Tmp;

int main() {
    Tmp x = { .x = 0, .y = 1 };

    assert(
        _Generic( x,
            struct Tmp: 1,
            default: 0
        )
    );

    assert(
        _Generic( x,
            Tmp: 1,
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
            Tmp: 1,
            default: 0
        )
    );

    assert( sizeof( x ) == sizeof( struct Tmp ) );
    static_assert( sizeof( x ) == sizeof( struct Tmp ) );

    assert( sizeof( typeof( x ) ) == sizeof( struct Tmp ) );
    static_assert( sizeof( typeof( x ) ) == sizeof( struct Tmp ) );

    assert( sizeof( x ) == sizeof( Tmp ) );
    static_assert( sizeof( x ) == sizeof( Tmp ) );

    assert( sizeof( typeof( x ) ) == sizeof( Tmp ) );
    static_assert( sizeof( typeof( x ) ) == sizeof( Tmp ) );

    return 0;
}
