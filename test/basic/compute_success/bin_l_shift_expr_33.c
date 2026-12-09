int main() {
    signed _BitInt( 4 ) x_00 = 0b0011 << 0;
    signed _BitInt( 4 ) x_01 = 0b0011 << 1;

    assert( x_00 == 0b0011 );
    assert( x_01 == 0b0110 );

    return 0;
}
