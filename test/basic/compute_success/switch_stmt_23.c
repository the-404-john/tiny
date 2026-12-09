int main() {
    int x = 0;
    int y = 0;
    int z = 0;

    switch ( 0 ) {
        case 0:
            x = 1;
            break;

        case 1:
            y = 1;

        default:
            z = 1;
    }

    assert( x == 1 );
    assert( y == 0 );
    assert( z == 0 );

    return 0;
}
