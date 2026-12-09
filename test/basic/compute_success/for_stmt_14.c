int main() {
    int x = 0;

    for ( int i = 0; i < 4; ++i ) {
        if ( i == 2 )
            break;

        for ( int j = 0; j < 4; ++j ) {
            x += 1;
        }
    }

    assert( x == 8 );

    return 0;
}
