struct Tmp {
    unsigned char arr[ 32767 ];
};

int main() {
    struct Tmp x = { };

    for ( int i = 0; i < 32767; ++i ) {
        x.arr[ i ] = i % 256;
    }

    for ( int i = 0; i < 32767; ++i ) {
        assert( x.arr[ i ] == i % 256 );
    }

    return 0;
}
