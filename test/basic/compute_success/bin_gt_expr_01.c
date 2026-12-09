int main() {
    int x = 0;
    int y = 1;

    assert( y > x );
    assert( !( x > y ) );

    assert( !( y > y ) );
    assert( !( x > x ) );

    return 0;
}
