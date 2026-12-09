int main() {
    typedef int X;

    X x = 0;
    auto y = x;

    assert(
        _Generic( ( y ),
            typeof( int ): 1,
            default: 0
        )
    );

    return 0;
}
