int main() {
    char x = '\0';
    char y = '\0';
    char z = 'a';

    assert( !( x != 0 ) );
    assert( !( x != x ) );

    assert( !( x != y ) );
    assert( !( y != x ) );

    assert( x != 1 );
    assert( 1 != x );

    assert( x != z );
    assert( z != x );

    return 0;
}
