int main() {
    int x = 0;

    for ( int i = 0; i < 4; ++i ) {
        if ( i == 2 )
            continue;

        x += 1;
    }

    assert( x == 3 );

    return 0;
}
