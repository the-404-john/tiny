int main() {
    auto x = ( union { int x; float y; } ){ .x = 0 };

    assert( x.x == 0 );

    assert(
        _Generic( ( x.x ),
            typeof( int ): 1,
            default: 0
        )
    );

    return 0;
}
