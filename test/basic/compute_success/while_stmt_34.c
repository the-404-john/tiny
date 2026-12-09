int main() {
    int x = 0;

    int i = 0;
    while ( i < 4 ) {
        for ( int j = 0; j < 4; ++j ) {
            x += 1;
            break;
        }

        i += 1;
    }

    assert( x == 4 );

    return 0;
}
