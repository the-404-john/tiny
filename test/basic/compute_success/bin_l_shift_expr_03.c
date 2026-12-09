int main() {
    signed char x_00 = 0b0000'1111 << 0;
    signed char x_01 = 0b0000'1111 << 1;
    signed char x_02 = 0b0000'1111 << 2;
    signed char x_03 = 0b0000'1111 << 3;

    assert( x_00 == 0b0000'1111 );
    assert( x_01 == 0b0001'1110 );
    assert( x_02 == 0b0011'1100 );
    assert( x_03 == 0b0111'1000 );

    return 0;
}
