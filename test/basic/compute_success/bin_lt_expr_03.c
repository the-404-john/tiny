int main() {
    char x = '\0';
    char y = 'a';

    assert( x < y );
    assert( !( y < x ) );

    assert( !( y < y ) );
    assert( !( x < x ) );

    return 0;
}
