int main() {
    unsigned x = 0;
    unsigned y = 1;

    assert( ( x ^ x ) == 0 );
    assert( ( x ^ y ) == 1 );
    assert( ( y ^ x ) == 1 );
    assert( ( y ^ y ) == 0 );

    return 0;
}
