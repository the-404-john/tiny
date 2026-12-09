int main() {
    int x = 0;

    int i = 0;
    while ( i < 4 ) {
        int j = 0;

        while ( j < 4 ) {
            x += 1;
            j += 1;
        }

        i += 1;
    }

    assert( x == 16 );

    return 0;
}
