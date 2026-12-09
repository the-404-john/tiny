int main() {
    _Decimal128 x = 0.1dl;
    auto y = 0.1dl;

    assert( x == y );
    assert(
        _Generic( ( y ),
            typeof( _Decimal128 ): 1,
            default: 0
        )
    );

    return 0;
}
