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
        }

        default: {
            int tmp = 3;
            z = tmp;
            break;
        }
    }

    assert( x == 1 );
    assert( y == 2 );
    assert( z == 3 );

    return 0;
}
