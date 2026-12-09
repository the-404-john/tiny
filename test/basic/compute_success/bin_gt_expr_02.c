int main() {
    unsigned x = 0;
    unsigned y = 1;

    assert( y > x );
    assert( !( x > y ) );

    assert( !( y > y ) );
    assert( !( x > x ) );

    return 0;
}
