int main() {
    int x = 0;

    int i = 0;
    do {
        for ( int j = 0; j < 4; ++j ) {
            x += 1;
            break;
        }

        i += 1;
    } while ( i < 4 );

    assert( x == 4 );

    return 0;
}
