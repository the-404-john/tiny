int main() {
    unsigned x = 0;
    unsigned y = 1;

    assert( ( x & x ) == 0 );
    assert( ( x & y ) == 0 );
    assert( ( y & x ) == 0 );
    assert( ( y & y ) == 1 );

    return 0;
}
