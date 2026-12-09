int main() {
    signed int x = -1;
    unsigned int y = 0;

    assert( !( y > x ) );
    assert( x > y );

    assert( !( y > y ) );
    assert( !( x > x ) );

    return 0;
}
