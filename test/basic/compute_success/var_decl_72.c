int main() {
    _Decimal32 x_01 = 1e-95df;
    _Decimal32 x_02 = 1e-101df;

    assert( x_01 > 0.0df );
    assert( x_02 > 0.0df );

    assert( x_02 < x_01 );

    _Decimal32 y_01 = -9.999999e96df;
    _Decimal32 y_02 = 9.999999e96df;

    assert( y_01 < 0.0df );
    assert( y_02 > 0.0df );

    return 0;
}
