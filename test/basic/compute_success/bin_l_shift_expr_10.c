int main() {
    unsigned short x_00 = 0b0000'0000'0000'1111u <<  0u;
    unsigned short x_01 = 0b0000'0000'0000'1111u <<  1u;
    unsigned short x_02 = 0b0000'0000'0000'1111u <<  2u;
    unsigned short x_03 = 0b0000'0000'0000'1111u <<  3u;
    unsigned short x_04 = 0b0000'0000'0000'1111u <<  4u;
    unsigned short x_05 = 0b0000'0000'0000'1111u <<  5u;
    unsigned short x_06 = 0b0000'0000'0000'1111u <<  6u;
    unsigned short x_07 = 0b0000'0000'0000'1111u <<  7u;
    unsigned short x_08 = 0b0000'0000'0000'1111u <<  8u;
    unsigned short x_09 = 0b0000'0000'0000'1111u <<  9u;
    unsigned short x_10 = 0b0000'0000'0000'1111u << 10u;
    unsigned short x_11 = 0b0000'0000'0000'1111u << 11u;
    unsigned short x_12 = 0b0000'0000'0000'1111u << 12u;

    assert( x_00 == 0b0000'0000'0000'1111u );
    assert( x_01 == 0b0000'0000'0001'1110u );
    assert( x_02 == 0b0000'0000'0011'1100u );
    assert( x_03 == 0b0000'0000'0111'1000u );
    assert( x_04 == 0b0000'0000'1111'0000u );
    assert( x_05 == 0b0000'0001'1110'0000u );
    assert( x_06 == 0b0000'0011'1100'0000u );
    assert( x_07 == 0b0000'0111'1000'0000u );
    assert( x_08 == 0b0000'1111'0000'0000u );
    assert( x_09 == 0b0001'1110'0000'0000u );
    assert( x_10 == 0b0011'1100'0000'0000u );
    assert( x_11 == 0b0111'1000'0000'0000u );
    assert( x_12 == 0b1111'0000'0000'0000u );

    return 0;
}
