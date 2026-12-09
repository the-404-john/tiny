int main() {
    int x = 0;

    for ( int i = 0; i < 4; ++i ) {
        int j = 0;

        while ( j < 4 ) {
            j += 1;

            if ( j == 2 )
                continue;

            x += 1;
        }
    }

    assert( x == 12 );

    return 0;
}
