int main() {
    int x = 0;

    int i = 0;
    do {
        i += 1;

        if ( i == 3 )
            break;

        int j = 0;
        do {
            x += 1;
            j += 1;
        } while ( j < 4 );

    } while ( i < 4 );

    assert( x == 8 );

    return 0;
}
