union Tmp {
    int x;
    float y;
};

int main() {
    typedef union Tmp X;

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

    assert( sizeof( X ) == sizeof( union Tmp ) );
    static_assert( sizeof( X ) == sizeof( union Tmp ) );

    assert( sizeof( typeof( X ) ) == sizeof( union Tmp ) );
    static_assert( sizeof( typeof( X ) ) == sizeof( union Tmp ) );


    return 0;
}
