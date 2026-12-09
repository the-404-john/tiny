int main() {
    _Decimal64 x_01 = 1e-383dd;
    _Decimal64 x_02 = 1e-398dd;

    assert( x_01 > 0.0dd );
    assert( x_02 > 0.0dd );

    assert( x_02 < x_01 );

    _Decimal64 y_01 = -9.999999999999999e384dd;
    _Decimal64 y_02 = 9.999999999999999e384dd;

    assert( y_01 < 0.0dd );
    assert( y_02 > 0.0dd );

    return 0;
}
