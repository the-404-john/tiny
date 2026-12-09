int main() {
    float x = 0.1f;
    auto y = 0.1f;

    assert( x == y );
    assert(
        _Generic( ( y ),
            typeof( float ): 1,
            default: 0
        )
    );

    return 0;
}
