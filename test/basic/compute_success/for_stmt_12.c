int main() {
    int x = 0;

    for ( int i = 0; i < 4; ++i ) {
        for ( int j = 0; j < 4; ++j ) {
            if ( j == 2 )
                break;

            x += 1;
        }
    }

    assert( x == 8 );

    return 0;
}
