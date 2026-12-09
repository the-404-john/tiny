int main() {
    int x = 0;

    if ( 1, 0 )
        x = 1;

    assert( x == 0 );

    return 0;
}
