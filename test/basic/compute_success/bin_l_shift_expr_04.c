int main() {
    unsigned char x_00 = 0b0000'1111u << 0u;
    unsigned char x_01 = 0b0000'1111u << 1u;
    unsigned char x_02 = 0b0000'1111u << 2u;
    unsigned char x_03 = 0b0000'1111u << 3u;
    unsigned char x_04 = 0b0000'1111u << 4u;

    assert( x_00 == 0b0000'1111u );
    assert( x_01 == 0b0001'1110u );
    assert( x_02 == 0b0011'1100u );
    assert( x_03 == 0b0111'1000u );
    assert( x_04 == 0b1111'0000u );

    return 0;
}
