int main() {
    unsigned char x_00 = 128u >> 0u;
    unsigned char x_01 = 128u >> 1u;
    unsigned char x_02 = 128u >> 2u;
    unsigned char x_03 = 128u >> 3u;
    unsigned char x_04 = 128u >> 4u;
    unsigned char x_05 = 128u >> 5u;
    unsigned char x_06 = 128u >> 6u;
    unsigned char x_07 = 128u >> 7u;

    assert( x_00 == 0b1000'0000u );
    assert( x_01 == 0b0100'0000u );
    assert( x_02 == 0b0010'0000u );
    assert( x_03 == 0b0001'0000u );
    assert( x_04 == 0b0000'1000u );
    assert( x_05 == 0b0000'0100u );
    assert( x_06 == 0b0000'0010u );
    assert( x_07 == 0b0000'0001u );

    return 0;
}
