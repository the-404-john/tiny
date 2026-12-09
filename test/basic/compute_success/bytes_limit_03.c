int main() {
    unsigned char arr[ 32767 ] = { };

    for ( int i = 0; i < 32767; ++i ) {
        arr[ i ] = i % 256;
    }

    for ( int i = 0; i < 32767; ++i ) {
        assert( arr[ i ] == i % 256 );
    }

    return 0;
}
