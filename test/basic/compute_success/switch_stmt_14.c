int main() {
    int x = 0;
    char y = 'a';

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
