int main() {
    signed short x = -5;
    unsigned short y = 10;

    assert( x < y );
    assert( !( y < x ) );

    assert( !( y < y ) );
    assert( !( x < x ) );

    return 0;
}
