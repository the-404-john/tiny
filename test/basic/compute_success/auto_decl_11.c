int main() {
    long double x = 0.1l;
    auto y = 0.1l;

    assert( x == y );
    assert(
        _Generic( ( y ),
            typeof( long double ): 1,
            default: 0
        )
    );

    return 0;
}
