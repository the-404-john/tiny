int main() {
    int x = 0;
    int y = 0;

    switch ( 0 ) {
        case 0:
            switch ( 1 ) {
                case 0:
                    y = 1;
                    break;

                case 1:
                    y = 2;
                    break;

                default:
                    y = 3;
                    break;
            }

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
    assert( y == 2 );

    return 0;
}
