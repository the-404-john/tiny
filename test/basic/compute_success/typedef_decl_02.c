enum Tmp : unsigned {
    X,
    Y,
    Z
};

int main() {
    typedef enum Tmp X;

    X x = Y;

    assert(
        _Generic( x,
            unsigned: 1,
            default: 0
        )
    );

    assert(
        _Generic( x,
            enum Tmp: 1,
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
            unsigned: 1,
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
        _Generic( ( typeof( x ) ){},
            X: 1,
            default: 0
        )
    );

    assert( sizeof( enum Tmp ) == sizeof( unsigned ) );
    static_assert( sizeof( enum Tmp ) == sizeof( unsigned ) );

    assert( sizeof( x ) == sizeof( enum Tmp ) );
    static_assert( sizeof( x ) == sizeof( enum Tmp ) );

    assert( sizeof( x ) == sizeof( unsigned ) );
    static_assert( sizeof( x ) == sizeof( unsigned ) );

    assert( sizeof( typeof( x ) ) == sizeof( enum Tmp ) );
    static_assert( sizeof( typeof( x ) ) == sizeof( enum Tmp ) );

    assert( sizeof( typeof( x ) ) == sizeof( unsigned ) );
    static_assert( sizeof( typeof( x ) ) == sizeof( unsigned ) );

    assert( sizeof( X ) == sizeof( enum Tmp ) );
    static_assert( sizeof( X ) == sizeof( enum Tmp ) );

    assert( sizeof( X ) == sizeof( unsigned ) );
    static_assert( sizeof( X ) == sizeof( unsigned ) );

    assert( sizeof( typeof( X ) ) == sizeof( enum Tmp ) );
    static_assert( sizeof( typeof( X ) ) == sizeof( enum Tmp ) );

    assert( sizeof( typeof( X ) ) == sizeof( unsigned ) );
    static_assert( sizeof( typeof( X ) ) == sizeof( unsigned ) );

    return 0;
}
