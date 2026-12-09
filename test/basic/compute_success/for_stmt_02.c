int main() {
    int x = 0;

    for ( int i = 0; i < 0; ++i ) {
        x += 1;
    }

    assert( x == 0 );

    return 0;
}
