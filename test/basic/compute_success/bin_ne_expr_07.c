int main() {
    signed int x = -1;
    unsigned int y = 0xffff'ffffu;

    signed int a = -2;
    unsigned int b = 0xffff'fffeu;

    assert( x == -1 );
    assert( x == x );

    assert( x == y );
    assert( y == x );

    assert( !( x == a ) );
    assert( !( x == b ) );

    return 0;
}
