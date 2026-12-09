int main() {
    int x = 0;

    for ( int i = 0; i < 4; ++i ) {
        if ( i == 2 )
            continue;

        for ( int j = 0; j < 4; ++j ) {
            x += 1;
        }
    }

    assert( x == 12 );

    return 0;
}
