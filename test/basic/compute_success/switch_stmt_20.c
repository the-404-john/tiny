int main() {
    int x = 0;
    int y = 97;

    switch ( y ) {
        case 'a':
            x = 1;
            break;

        case 'b':
            x = 2;
            break;

        default:
            x = 3;
            break;
    }

    assert( x == 1 );

    return 0;
}
