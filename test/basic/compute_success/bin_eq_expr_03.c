int main() {
    char x = '\0';
    char y = '\0';
    char z = 'a';

    assert( x == 0 );
    assert( x == x );

    assert( x == y );
    assert( y == x );

    assert( !( x == z ) );

    return 0;
}
