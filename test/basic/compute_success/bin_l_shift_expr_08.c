int main() {
    unsigned short x_00 = 1u <<  0u;
    unsigned short x_01 = 1u <<  1u;
    unsigned short x_02 = 1u <<  2u;
    unsigned short x_03 = 1u <<  3u;
    unsigned short x_04 = 1u <<  4u;
    unsigned short x_05 = 1u <<  5u;
    unsigned short x_06 = 1u <<  6u;
    unsigned short x_07 = 1u <<  7u;
    unsigned short x_08 = 1u <<  8u;
    unsigned short x_09 = 1u <<  9u;
    unsigned short x_10 = 1u << 10u;
    unsigned short x_11 = 1u << 11u;
    unsigned short x_12 = 1u << 12u;
    unsigned short x_13 = 1u << 13u;
    unsigned short x_14 = 1u << 14u;
    unsigned short x_15 = 1u << 15u;

    assert( x_00 == 0b0000'0000'0000'0001u );
    assert( x_01 == 0b0000'0000'0000'0010u );
    assert( x_02 == 0b0000'0000'0000'0100u );
    assert( x_03 == 0b0000'0000'0000'1000u );
    assert( x_04 == 0b0000'0000'0001'0000u );
    assert( x_05 == 0b0000'0000'0010'0000u );
    assert( x_06 == 0b0000'0000'0100'0000u );
    assert( x_07 == 0b0000'0000'1000'0000u );
    assert( x_08 == 0b0000'0001'0000'0000u );
    assert( x_09 == 0b0000'0010'0000'0000u );
    assert( x_10 == 0b0000'0100'0000'0000u );
    assert( x_11 == 0b0000'1000'0000'0000u );
    assert( x_12 == 0b0001'0000'0000'0000u );
    assert( x_13 == 0b0010'0000'0000'0000u );
    assert( x_14 == 0b0100'0000'0000'0000u );
    assert( x_15 == 0b1000'0000'0000'0000u );

    return 0;
}

