int main() {
    unsigned char x_00 = 1u << 0u;
    unsigned char x_01 = 1u << 1u;
    unsigned char x_02 = 1u << 2u;
    unsigned char x_03 = 1u << 3u;
    unsigned char x_04 = 1u << 4u;
    unsigned char x_05 = 1u << 5u;
    unsigned char x_06 = 1u << 6u;
    unsigned char x_07 = 1u << 7u;

    assert( x_00 == 0b0000'0001u );
    assert( x_01 == 0b0000'0010u );
    assert( x_02 == 0b0000'0100u );
    assert( x_03 == 0b0000'1000u );
    assert( x_04 == 0b0001'0000u );
    assert( x_05 == 0b0010'0000u );
    assert( x_06 == 0b0100'0000u );
    assert( x_07 == 0b1000'0000u );

    return 0;
}
