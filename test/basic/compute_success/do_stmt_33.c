int main() {
    int x = 0;

    int i = 0;
    do {
        for ( int j = 0; j < 4; ++j ) {
            if ( j == 2 )
                continue;

            x += 1;
        }

        i += 1;
    } while ( i < 4 );

    assert( x == 12 );

    return 0;
}
