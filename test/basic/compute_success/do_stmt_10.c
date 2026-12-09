int main() {
    int x = 0;

    int i = 0;
    do {
        int j = 0;

        do {
            j += 1;

            if ( j == 2 )
                break;

            x += 1;
        } while ( j < 4 );

        i += 1;
    } while ( i < 4 );

    assert( x == 4 );

    return 0;
}
