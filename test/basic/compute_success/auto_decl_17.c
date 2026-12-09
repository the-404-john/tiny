int main() {
    struct Tmp {
        int x;
        int y;
    };

    auto x = ( struct Tmp ){ .x = 0, .y = 1 };

    assert( x.x == 0 );
    assert( x.y == 1 );

    assert(
        _Generic( ( x ),
            typeof( struct Tmp ): 1,
            default: 0
        )
    );

    assert(
        _Generic( ( x.x ),
            typeof( int ): 1,
            default: 0
        )
    );

    assert(
        _Generic( ( x.y ),
            typeof( int ): 1,
            default: 0
        )
    );

    return 0;
}
