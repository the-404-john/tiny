int main() {
    signed short x_00 = 1 <<  0;
    signed short x_01 = 1 <<  1;
    signed short x_02 = 1 <<  2;
    signed short x_03 = 1 <<  3;
    signed short x_04 = 1 <<  4;
    signed short x_05 = 1 <<  5;
    signed short x_06 = 1 <<  6;
    signed short x_07 = 1 <<  7;
    signed short x_08 = 1 <<  8;
    signed short x_09 = 1 <<  9;
    signed short x_10 = 1 << 10;
    signed short x_11 = 1 << 11;
    signed short x_12 = 1 << 12;
    signed short x_13 = 1 << 13;
    signed short x_14 = 1 << 14;

    assert( x_00 == 0b0000'0000'0000'0001 );
    assert( x_01 == 0b0000'0000'0000'0010 );
    assert( x_02 == 0b0000'0000'0000'0100 );
    assert( x_03 == 0b0000'0000'0000'1000 );
    assert( x_04 == 0b0000'0000'0001'0000 );
    assert( x_05 == 0b0000'0000'0010'0000 );
    assert( x_06 == 0b0000'0000'0100'0000 );
    assert( x_07 == 0b0000'0000'1000'0000 );
    assert( x_08 == 0b0000'0001'0000'0000 );
    assert( x_09 == 0b0000'0010'0000'0000 );
    assert( x_10 == 0b0000'0100'0000'0000 );
    assert( x_11 == 0b0000'1000'0000'0000 );
    assert( x_12 == 0b0001'0000'0000'0000 );
    assert( x_13 == 0b0010'0000'0000'0000 );
    assert( x_14 == 0b0100'0000'0000'0000 );

    return 0;
}
