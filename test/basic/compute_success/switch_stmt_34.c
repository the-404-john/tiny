int main() {
    int x = 0;
    int y = 0;
    int z = 0;

    switch ( 0 ) {
        case 0: {
            int tmp = 1;
            x = tmp;
        }

        case 1: {
            int tmp = 2;
            y = tmp;
            break;
        }

        default: {
            int tmp = 3;
            z = tmp;
        }
    }

    assert( x == 1 );
    assert( y == 2 );
    assert( z == 0 );

    return 0;
}
