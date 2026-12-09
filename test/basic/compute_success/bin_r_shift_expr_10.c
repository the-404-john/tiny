int main() {
    unsigned short x_00 = 0b1111'0000'0000'0000u >>  0u;
    unsigned short x_01 = 0b1111'0000'0000'0000u >>  1u;
    unsigned short x_02 = 0b1111'0000'0000'0000u >>  2u;
    unsigned short x_03 = 0b1111'0000'0000'0000u >>  3u;
    unsigned short x_04 = 0b1111'0000'0000'0000u >>  4u;
    unsigned short x_05 = 0b1111'0000'0000'0000u >>  5u;
    unsigned short x_06 = 0b1111'0000'0000'0000u >>  6u;
    unsigned short x_07 = 0b1111'0000'0000'0000u >>  7u;
    unsigned short x_08 = 0b1111'0000'0000'0000u >>  8u;
    unsigned short x_09 = 0b1111'0000'0000'0000u >>  9u;
    unsigned short x_10 = 0b1111'0000'0000'0000u >> 10u;
    unsigned short x_11 = 0b1111'0000'0000'0000u >> 11u;
    unsigned short x_12 = 0b1111'0000'0000'0000u >> 12u;
    unsigned short x_13 = 0b1111'0000'0000'0000u >> 13u;
    unsigned short x_14 = 0b1111'0000'0000'0000u >> 14u;
    unsigned short x_15 = 0b1111'0000'0000'0000u >> 15u;

    assert( x_00 == 0b1111'0000'0000'0000u );
    assert( x_01 == 0b0111'1000'0000'0000u );
    assert( x_02 == 0b0011'1100'0000'0000u );
    assert( x_03 == 0b0001'1110'0000'0000u );
    assert( x_04 == 0b0000'1111'0000'0000u );
    assert( x_05 == 0b0000'0111'1000'0000u );
    assert( x_06 == 0b0000'0011'1100'0000u );
    assert( x_07 == 0b0000'0001'1110'0000u );
    assert( x_08 == 0b0000'0000'1111'0000u );
    assert( x_09 == 0b0000'0000'0111'1000u );
    assert( x_10 == 0b0000'0000'0011'1100u );
    assert( x_11 == 0b0000'0000'0001'1110u );
    assert( x_12 == 0b0000'0000'0000'1111u );
    assert( x_13 == 0b0000'0000'0000'0111u );
    assert( x_14 == 0b0000'0000'0000'0011u );
    assert( x_15 == 0b0000'0000'0000'0001u );

    return 0;
}
