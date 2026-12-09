int main() {
    float x_01 = 1.17549435e-38f;
    float y_01 = 1.40129846e-45f;

    float x_02 = 0x1p-126f;
    float y_02 = 0x1p-149f;

    assert( x_01 == x_02 );
    assert( y_01 == y_02 );

    float x_03 = 3.40282347e+38f;
    float x_04 = 0x1.fffffep+127f;

    assert( x_03 == x_04 );

    return 0;
}
