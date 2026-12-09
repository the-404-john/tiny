int main() {
    int x = 0;

    do {
        x += 1;
    } while ( x < 4 );

    assert( x == 4 );

    return 0;
}
