int main() {
    enum Tmp : unsigned {
        X,
        Y,
        Z
    };

    auto x = X;

    assert( x == 0 );
    assert( x == X );
    assert(
        _Generic( ( x ),
            typeof( unsigned ): 1,
            default: 0
        )
    );

    assert(
        _Generic( ( x ),
            typeof( enum Tmp ): 1,
            default: 0
        )
    );

    assert(
        _Generic( ( X ),
            typeof( unsigned ): 1,
            default: 0
        )
    );

    assert(
        _Generic( ( X ),
            typeof( enum Tmp ): 1,
            default: 0
        )
    );

    return 0;
}
