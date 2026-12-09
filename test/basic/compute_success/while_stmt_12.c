int main() {
    int x = 0;

    int i = 0;
    while ( i < 4 ) {
        int j = 0;

        while ( j < 4 ) {
            j += 1;

            if ( j == 2 )
                break;

            x += 1;
        }

        i += 1;
    }

    assert( x == 4 );

    return 0;
}
