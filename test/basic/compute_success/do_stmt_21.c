int main() {
    int x = -1;

    do {
        x += 1;
    } while ( x );

    assert( x == 0 );

    return 0;
}
