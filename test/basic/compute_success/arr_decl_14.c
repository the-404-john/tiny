int main() {
    int arr[ 2 ][ 2 ] = {
        [ 1 ] = { 3, 4 },
        [ 0 ] = { 1, 2 }
    };

    assert( arr[ 0 ][ 0 ] == 1 );
    assert( arr[ 0 ][ 1 ] == 2 );

    assert( arr[ 1 ][ 0 ] == 3 );
    assert( arr[ 1 ][ 1 ] == 4 );

    return 0;
}
