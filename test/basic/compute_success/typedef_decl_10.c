typedef union Tmp {
    int x;
    float y;
} X;

int main() {
    X x = { .x = 0 };

    assert(
        _Generic( x,
            union Tmp: 1,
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
            union Tmp: 1,
            default: 0
        )
    );

    assert(
        _Generic( ( typeof( x ) ){},
            X: 1,
            default: 0
        )
    );

    assert( sizeof( x ) == sizeof( union Tmp ) );
    static_assert( sizeof( x ) == sizeof( union Tmp ) );

    assert( sizeof( typeof( x ) ) == sizeof( union Tmp ) );
    static_assert( sizeof( typeof( x ) ) == sizeof( union Tmp ) );

    assert( sizeof( x ) == sizeof( X ) );
    static_assert( sizeof( x ) == sizeof( X ) );

    assert( sizeof( typeof( x ) ) == sizeof( X ) );
    static_assert( sizeof( typeof( x ) ) == sizeof( X ) );

    return 0;
}
