int main() {
    int x = 0;

    int i = 0;
    do {
        int j = 0;

        do {
            x += 1;
            j += 1;
        } while ( j < 4 );

        i += 1;
    } while ( i < 4 );

    assert( x == 16 );

    return 0;
}
