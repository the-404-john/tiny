int main() {
    signed _BitInt( 4 ) x_00 = 0b0100wb >> 0;
    signed _BitInt( 4 ) x_01 = 0b0100wb >> 1;
    signed _BitInt( 4 ) x_02 = 0b0100wb >> 2;
    signed _BitInt( 4 ) x_03 = 0b0100wb >> 3;

    assert( x_00 == 0b0100wb );
    assert( x_01 == 0b0010wb );
    assert( x_02 == 0b0001wb );
    assert( x_03 == 0b0000wb );

    return 0;
}
