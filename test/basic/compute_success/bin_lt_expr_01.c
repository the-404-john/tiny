int main() {
    int x = 0;
    int y = 1;

    assert( x < y );
    assert( !( y < x ) );

    assert( !( y < y ) );
    assert( !( x < x ) );

    return 0;
}
