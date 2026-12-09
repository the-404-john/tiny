int main() {
    signed int x = -1;
    unsigned int y = 0;

    assert( !( x < y ) );
    assert( y < x );

    assert( !( y < y ) );
    assert( !( x < x ) );

    return 0;
}
