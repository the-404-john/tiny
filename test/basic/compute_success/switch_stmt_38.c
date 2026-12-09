int main() {
    int x = 0;
    int y = 0;
    int z = 0;

    switch ( 0 ) {
        case 0:
            if ( false ) {
                x = 1;
            } else {
                x = 2;
                break;
            }

        case 1:
            y = 2;
            break;

        default:
            z = 3;
            break;
    }

    assert( x == 2 );
    assert( y == 0 );
    assert( z == 0 );

    return 0;
}
