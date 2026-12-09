int main() {
    _Decimal32 x = 0.1df;
    auto y = 0.1df;

    assert( x == y );
    assert(
        _Generic( ( y ),
            typeof( _Decimal32 ): 1,
            default: 0
        )
    );

    return 0;
}
