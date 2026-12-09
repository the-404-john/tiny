int main() {
    unsigned _BitInt( 4 ) x_00 = 0b1000wbu >> 0;
    unsigned _BitInt( 4 ) x_01 = 0b1000wbu >> 1;
    unsigned _BitInt( 4 ) x_02 = 0b1000wbu >> 2;
    unsigned _BitInt( 4 ) x_03 = 0b1000wbu >> 3;

    assert( x_00 == 0b1000wbu );
    assert( x_01 == 0b0100wbu );
    assert( x_02 == 0b0010wbu );
    assert( x_03 == 0b0001wbu );

    return 0;
}
