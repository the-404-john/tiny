int main() {
    int x = 0;

    for ( int i = 0; i < 4; ++i ) {
        if ( i == 2 )
            break;

        x += 1;
    }

    assert( x == 2 );

    return 0;
}
