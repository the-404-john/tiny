int main() {
    int x = 0;

    switch ( 0 ) {
        case 1: {
            int y = 1;

            x = y;
            break;
        }

        case 2: {
            int y = 2;

            x = y;
            break;
        }

        default: {
            int y = 3;

            x = y;
            break;
        }
    }

    assert( x == 3 );

    return 0;
}
