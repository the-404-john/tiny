int main() {
    char arr[ 32767 ] = {};

    for ( int i = 0; i < 32767; ++i ) {
        assert( arr[ i ] == 0 );
    }

    return 0;
}
