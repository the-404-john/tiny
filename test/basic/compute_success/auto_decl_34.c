int main() {
    auto x = 1wb;

    assert( x == 1wb );

    assert(
        _Generic( ( x ),
            typeof( char ): 0,
            default: 1
        )
    );

    assert(
        _Generic( ( x ),
            typeof( short ): 0,
            default: 1
        )
    );

    assert(
        _Generic( ( x ),
            typeof( int ): 0,
            default: 1
        )
    );

    assert(
        _Generic( ( x ),
            typeof( unsigned ): 0,
            default: 1
        )
    );

    assert(
        _Generic( ( x ),
            typeof( _BitInt( 2 ) ): 1,
            default: 0
        )
    );

    return 0;
}
