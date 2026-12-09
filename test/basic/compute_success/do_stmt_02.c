int main() {
    int x = 0;

    do {
        x += 1;
    } while ( x < 0 );

    assert( x == 1 );

    return 0;
}
