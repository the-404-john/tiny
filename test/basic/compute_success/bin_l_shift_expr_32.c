int main() {
    unsigned _BitInt( 4 ) x_00 = 0b0001u << 0u;
    unsigned _BitInt( 4 ) x_01 = 0b0001u << 1u;
    unsigned _BitInt( 4 ) x_02 = 0b0001u << 2u;
    unsigned _BitInt( 4 ) x_03 = 0b0001u << 3u;

    assert( x_00 == 0b0001u );
    assert( x_01 == 0b0010u );
    assert( x_02 == 0b0100u );
    assert( x_03 == 0b1000u );

    return 0;
}
