int main() {
    signed char x_00 = 1 << 0;
    signed char x_01 = 1 << 1;
    signed char x_02 = 1 << 2;
    signed char x_03 = 1 << 3;
    signed char x_04 = 1 << 4;
    signed char x_05 = 1 << 5;
    signed char x_06 = 1 << 6;

    assert( x_00 == 0b0000'0001 );
    assert( x_01 == 0b0000'0010 );
    assert( x_02 == 0b0000'0100 );
    assert( x_03 == 0b0000'1000 );
    assert( x_04 == 0b0001'0000 );
    assert( x_05 == 0b0010'0000 );
    assert( x_06 == 0b0100'0000 );

    return 0;
}
