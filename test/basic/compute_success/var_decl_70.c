int main() {
    double x_01 = 2.2250738585072014e-308;;
    double y_01 = 4.9406564584124654e-324;

    double x_02 = 0x1p-1022;
    double y_02 = 0x1p-1074;

    assert( x_01 == x_02 );
    assert( y_01 == y_02 );

    double x_03 = 1.7976931348623157e+308;
    double x_04 = 0x1.fffffffffffffp+1023;

    assert( x_03 == x_04 );

    return 0;
}
