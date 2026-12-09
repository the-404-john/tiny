int main() {
    signed _BitInt( 4 ) x_00 = 0b0001 << 0;
    signed _BitInt( 4 ) x_01 = 0b0001 << 1;
    signed _BitInt( 4 ) x_02 = 0b0001 << 2;

    assert( x_00 == 0b0001 );
    assert( x_01 == 0b0010 );
    assert( x_02 == 0b0100 );

    return 0;
}
