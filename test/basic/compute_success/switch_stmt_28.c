int main() {
    int x = 0;
    int y = 0;
    int z = 0;

    switch ( 0 ) {
        case -1:
            x = 1;
            break;

        case 0:
        case 1:
            y = 1;
            break;

        default:
            z = 1;
            break;
    }

    assert( x == 0 );
    assert( y == 1 );
    assert( z == 0 );

    return 0;
}
