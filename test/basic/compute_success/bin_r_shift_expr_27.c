int main() {
    signed _BitInt( 4 ) x_00 = 0b0111wb >> 0;
    signed _BitInt( 4 ) x_01 = 0b0111wb >> 1;
    signed _BitInt( 4 ) x_02 = 0b0111wb >> 2;
    signed _BitInt( 4 ) x_03 = 0b0111wb >> 3;

    assert( x_00 == 0b0111wb );
    assert( x_01 == 0b0011wb );
    assert( x_02 == 0b0001wb );
    assert( x_03 == 0b0000wb );

    return 0;
}
