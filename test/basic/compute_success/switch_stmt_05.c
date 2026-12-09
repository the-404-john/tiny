int main() {
    int x = 0;

    switch ( 'a' ) {
        case 'b':
            x = 1;
            break;

        case 'a':
            x = 2;
            break;

        default:
            x = 3;
            break;
    }

    assert( x == 2 );

    return 0;
}
