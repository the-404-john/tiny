int main() {
    int x = 0;

    while ( x < 0 ) {
        x += 1;
    }

    assert( x == 0 );

    return 0;
}
