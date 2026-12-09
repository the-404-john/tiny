int main() {
    int x = 0;

    int i = 0;
    while ( i < 4 ) {
        i += 1;

        if ( i == 3 )
            continue;

        int j = 0;
        while ( j < 4 ) {
            x += 1;
            j += 1;
        }
    }

    assert( x == 12 );

    return 0;
}
