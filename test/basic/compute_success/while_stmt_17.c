int main() {
    int x = 0;

    while ( false ) {
        x += 1;
    }

    assert( x == 0 );

    return 0;
}
