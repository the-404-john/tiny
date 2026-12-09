int main() {
    signed short x = -1;
    unsigned short y = 0xffffu;

    assert( ( x | y ) == 0xffff'ffff );

    _BitInt( 2 ) x_02 = -2wb;
    _BitInt( 4 ) y_02 = 7wb;

    assert( ( x_02 | y_02 ) == -1 );

    return 0;
}
