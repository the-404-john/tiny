int main() {
    _Decimal128 x_01 = 1e-6143dl;
    _Decimal128 x_02 = 1e-6176dl;

    assert( x_01 > 0.0dl );
    assert( x_02 > 0.0dl );

    assert( x_02 < x_01 );

    _Decimal128 y_01 = -9.999999999999999999999999999999999e6144dl;
    _Decimal128 y_02 = 9.999999999999999999999999999999999e6144dl;

    assert( y_01 < 0.0dl );
    assert( y_02 > 0.0dl );

    return 0;
}
