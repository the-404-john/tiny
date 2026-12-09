int main() {
    int x = 1;

    if ( x )
        x = 2;

    assert( x == 2 );

    return 0;
}
