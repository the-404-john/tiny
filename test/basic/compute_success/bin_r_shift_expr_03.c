int main() {
    signed char x_00 = 0b0111'1000 >> 0;
    signed char x_01 = 0b0111'1000 >> 1;
    signed char x_02 = 0b0111'1000 >> 2;
    signed char x_03 = 0b0111'1000 >> 3;
    signed char x_04 = 0b0111'1000 >> 4;
    signed char x_05 = 0b0111'1000 >> 5;
    signed char x_06 = 0b0111'1000 >> 6;
    signed char x_07 = 0b0111'1000 >> 7;

    assert( x_00 == 0b0111'1000 );
    assert( x_01 == 0b0011'1100 );
    assert( x_02 == 0b0001'1110 );
    assert( x_03 == 0b0000'1111 );
    assert( x_04 == 0b0000'0111 );
    assert( x_05 == 0b0000'0011 );
    assert( x_06 == 0b0000'0001 );
    assert( x_07 == 0b0000'0000 );

    return 0;
}
