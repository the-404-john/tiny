int main() {
    char x = '\0';
    char y = 'a';

    assert( y > x );
    assert( !( x > y ) );

    assert( !( y > y ) );
    assert( !( x > x ) );

    return 0;
}
