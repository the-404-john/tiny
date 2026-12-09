int main() {
    int x = 0;

    do {
        x += 1;
    } while ( 0 ? 1 : 0 );

    assert( x == 1 );

    return 0;
}
