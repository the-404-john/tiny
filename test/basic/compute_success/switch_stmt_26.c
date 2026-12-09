int main() {
    int x = 0;
    int y = 0;
    int z = 0;

    switch ( 0 ) {
        case 0:
            x = 1;

        case 1:
            y = 1;

        default:
            z = 1;
            break;
    }

    assert( x == 1 );
    assert( y == 1 );
    assert( z == 1 );

    return 0;
}
