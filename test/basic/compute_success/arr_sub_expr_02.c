int main() {
    int arr[ 4 ] = { 0, 1, 2, 3 };

    for ( int i = 0; i < 4; ++i ) {
        assert( arr[ i ] == i );
    }

    return 0;
}
