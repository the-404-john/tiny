int main() {
    auto x = nullptr;

    assert(
        _Generic( ( x ),
            typeof( char * ): 0,
            default: 1
        )
    );

    assert(
        _Generic( ( x ),
            typeof( short * ): 0,
            default: 1
        )
    );

    assert(
        _Generic( ( x ),
            typeof( int * ): 0,
            default: 1
        )
    );

    assert(
        _Generic( ( x ),
            typeof( long * ): 0,
            default: 1
        )
    );

    assert(
        _Generic( ( x ),
            typeof( long long * ): 0,
            default: 1
        )
    );

    assert(
        _Generic( ( x ),
            typeof( void * ): 0,
            default: 1
        )
    );

    assert(
        _Generic( ( x ),
            typeof( nullptr ): 1,
            default: 0
        )
    );

    return 0;
}
