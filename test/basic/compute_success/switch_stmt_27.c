int main() {
    int x = 0;
    int y = 0;

    switch ( 0 ) {
        case 0:
        case 1:
            x = 1;
            break;

        default:
            y = 1;
    }

    assert( x == 1 );
    assert( y == 0 );

    return 0;
}
