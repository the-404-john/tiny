int main() {
    unsigned x = 0;
    unsigned y = 1;

    assert( x < y );
    assert( !( y < x ) );

    assert( !( y < y ) );
    assert( !( x < x ) );

    return 0;
}
