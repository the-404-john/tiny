int main() {
    int x = 1;
    int y = 2;

    const int arr[ 2 ] = { x, y };

    assert( x == 1 );
    assert( y == 2 );

    assert( arr[ 0 ] == 1 );
    assert( arr[ 1 ] == 2 );

    x = 3;
    y = 4;

    assert( x == 3 );
    assert( y == 4 );

    assert( arr[ 0 ] == 1 );
    assert( arr[ 1 ] == 2 );

    return 0;
}
