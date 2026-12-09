int main() {
    int x = 0;

    switch ( 0 ) {
        case 0:
            int a = 1;
            x = a;
            break;

        case 1:
            int b = 2;
            x = b;
            break;

        default:
            int c = 3;
            x = c;
            break;
    }

    assert( x == 1 );

    return 0;
}
