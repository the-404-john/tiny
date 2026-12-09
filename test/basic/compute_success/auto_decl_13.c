int main() {
    _Decimal64 x = 0.1dd;
    auto y = 0.1dd;

    assert( x == y );
    assert(
        _Generic( ( y ),
            typeof( _Decimal64 ): 1,
            default: 0
        )
    );

    return 0;
}
