int main() {
    int x = 0;

    do {
        x += 1;
    } while ( false );

    assert( x == 1 );

    return 0;
}
