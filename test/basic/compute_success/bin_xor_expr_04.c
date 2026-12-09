int main() {
    signed short x_01 = -1;
    unsigned short y_01 = 0xffffu;

    assert( ( x_01 ^ y_01 ) == 0xffff'0000 );

    _BitInt( 2 ) x_02 = -2wb;
    _BitInt( 4 ) y_02 = 7wb;

    assert( ( x_02 ^ y_02 ) == -7wb );

    return 0;
}
