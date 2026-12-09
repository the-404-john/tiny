int main() {
    int x = 0;

    while ( x < 0 )
        x += 1;
        x += 1;

    assert( x == 1 );

    return 0;
}
