typedef union {
    int x;
    float y;
} Tmp;

int main() {
    Tmp x = { .x = 0 };

    assert(
        _Generic( x,
            Tmp: 1,
            default: 0
        )
    );

    assert(
        _Generic( ( typeof( x ) ){},
            Tmp: 1,
            default: 0
        )
    );

    assert( sizeof( x ) == sizeof( Tmp ) );
    static_assert( sizeof( x ) == sizeof( Tmp ) );

    assert( sizeof( typeof( x ) ) == sizeof( Tmp ) );
    static_assert( sizeof( typeof( x ) ) == sizeof( Tmp ) );

    return 0;
}
