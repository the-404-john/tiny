struct Tmp {
    char arr[ 32767 ];
};

int main() {
    struct Tmp x = {};

    for ( int i = 0; i < 32767; ++i ) {
        assert( x.arr[ i ] == 0 );
    }

    return 0;
}
