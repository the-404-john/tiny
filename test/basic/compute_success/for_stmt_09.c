int main() {
    int x = 0;

    for ( int i = 0; i < 4; ++i ) {
        for ( int j = 0; j < 4; ++j ) {
            x += 1;
        }
    }

    assert( x == 16 );

    return 0;
}
