int main() {
    enum Tmp {
        X,
        Y,
        Z
    };

    auto x = X;

    assert( x == 0 );
    assert( x == X );
    assert(
        _Generic( ( x ),
            typeof( int ): 1,
            default: 0
        )
    );

    assert(
        _Generic( ( x ),
            typeof( enum Tmp ): 0,
            default: 1
        )
    );

    assert(
        _Generic( ( X ),
            typeof( int ): 1,
            default: 0
        )
    );

    assert(
        _Generic( ( X ),
            typeof( enum Tmp ): 0,
            default: 1
        )
    );

    return 0;
}
