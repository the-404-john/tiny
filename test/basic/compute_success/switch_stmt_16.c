int main() {
    int x = 0;
    char y = 'a';

    switch ( y ) {
        case 'b':
            x = 1;
            break;

        case 'c':
            x = 2;
            break;

        default:
            x = 3;
            break;
    }

    assert( x == 3 );

    return 0;
}
