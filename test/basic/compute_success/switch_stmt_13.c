int main() {
    int x = 0;
    int y = 0;

    switch ( y ) {
        case 1:
            x = 1;
            break;

        case 2:
            x = 2;
            break;

        default:
            x = 3;
            break;
    }

    assert( x == 3 );

    return 0;
}
