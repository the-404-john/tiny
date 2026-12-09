int main() {
    int x = 0;

    for ( int i = 0; i < 4; ++i ) {
        assert( x == i );

        if ( i == 2 )
            return 0;

        x += 1;
    }

    return 1;
}
