int main() {
    signed short x = -5;
    unsigned short y = 10;

    assert( y > x );
    assert( !( x > y ) );

    assert( !( y > y ) );
    assert( !( x > x ) );

    return 0;
}
