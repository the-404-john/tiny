typedef enum Tmp {
    X,
    Y,
    Z
} Tmp;

int main() {
    Tmp x = X;

    assert(
        _Generic( x,
            enum Tmp: 1,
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
            enum Tmp: 1,
            default: 0
        )
    );

    assert(
        _Generic( ( typeof( Tmp ) ){},
            Tmp: 1,
            default: 0
        )
    );

    assert( sizeof( x ) == sizeof( enum Tmp ) );
    static_assert( sizeof( x ) == sizeof( enum Tmp ) );

    assert( sizeof( x ) == sizeof( Tmp ) );
    static_assert( sizeof( x ) == sizeof( Tmp ) );

    assert( sizeof( typeof( x ) ) == sizeof( enum Tmp ) );
    static_assert( sizeof( typeof( x ) ) == sizeof( enum Tmp ) );

    assert( sizeof( typeof( x ) ) == sizeof( Tmp ) );
    static_assert( sizeof( typeof( x ) ) == sizeof( Tmp ) );

    assert( sizeof( Tmp ) == sizeof( enum Tmp ) );
    static_assert( sizeof( Tmp ) == sizeof( enum Tmp ) );

    assert( sizeof( typeof( Tmp ) ) == sizeof( enum Tmp ) );
    static_assert( sizeof( typeof( Tmp ) ) == sizeof( enum Tmp ) );

    return 0;
}
