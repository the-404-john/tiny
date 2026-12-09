int main() {
    int x = 0;

    for ( int i = 0; i < 4; ++i ) {
        while ( true ) {
            x += 1;
            break;
        }
    }

    assert( x == 4 );

    return 0;
}
