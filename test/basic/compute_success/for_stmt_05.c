int main() {
    int x = 0;

    for ( int i = 0; i < 4; ++i, ++x ) {
        x += 1;
    }

    assert( x == 8 );

    return 0;
}
