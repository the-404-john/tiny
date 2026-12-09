int main() {
    signed char x_00 = 64 >> 0;
    signed char x_01 = 64 >> 1;
    signed char x_02 = 64 >> 2;
    signed char x_03 = 64 >> 3;
    signed char x_04 = 64 >> 4;
    signed char x_05 = 64 >> 5;
    signed char x_06 = 64 >> 6;
    signed char x_07 = 64 >> 7;

    assert( x_00 == 0b0100'0000 );
    assert( x_01 == 0b0010'0000 );
    assert( x_02 == 0b0001'0000 );
    assert( x_03 == 0b0000'1000 );
    assert( x_04 == 0b0000'0100 );
    assert( x_05 == 0b0000'0010 );
    assert( x_06 == 0b0000'0001 );
    assert( x_07 == 0b0000'0000 );

    return 0;
}
