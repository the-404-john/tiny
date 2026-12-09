int main() {
    unsigned char x_00 = 0b1111'0000u >> 0u;
    unsigned char x_01 = 0b1111'0000u >> 1u;
    unsigned char x_02 = 0b1111'0000u >> 2u;
    unsigned char x_03 = 0b1111'0000u >> 3u;
    unsigned char x_04 = 0b1111'0000u >> 4u;
    unsigned char x_05 = 0b1111'0000u >> 5u;
    unsigned char x_06 = 0b1111'0000u >> 6u;
    unsigned char x_07 = 0b1111'0000u >> 7u;

    assert( x_00 == 0b1111'0000u );
    assert( x_01 == 0b0111'1000u );
    assert( x_02 == 0b0011'1100u );
    assert( x_03 == 0b0001'1110u );
    assert( x_04 == 0b0000'1111u );
    assert( x_05 == 0b0000'0111u );
    assert( x_06 == 0b0000'0011u );
    assert( x_07 == 0b0000'0001u );

    return 0;
}
