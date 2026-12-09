int main() {
    int x = 0;

    switch ( 0 ) {
        case 0:
            x = 1;
            break;

        case 1:
            x = 2;
            break;

        default:
            x = 3;
            break;
    }

    assert( x == 1 );

    return 0;
}
