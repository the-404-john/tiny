typedef struct Tmp Tmp;

struct Tmp {
    int val;
    Tmp *next;
};

int main() {
    Tmp x = { .val = 0, .next = nullptr };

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
