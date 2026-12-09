int main() {
    union Tmp {
        int x;
        float y;
    };

    auto x = ( union Tmp ){ .x = 0 };

    assert( x.x == 0 );

    assert(
        _Generic( ( x ),
            typeof( union Tmp ): 1,
            default: 0
        )
    );

    assert(
        _Generic( ( x.x ),
            typeof( int ): 1,
            default: 0
        )
    );

    return 0;
}
