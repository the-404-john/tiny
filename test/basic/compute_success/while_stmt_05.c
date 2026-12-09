int main() {
    int x = 0;

    while ( x < 4 )
        x += 1;
        x += 1;

    assert( x == 5 );

    return 0;
}
