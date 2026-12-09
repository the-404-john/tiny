int main() {
    double x = 0.1;
    auto y = 0.1;

    assert( x == y );
    assert(
        _Generic( ( y ),
            typeof( double ): 1,
            default: 0
        )
    );


    return 0;
}
