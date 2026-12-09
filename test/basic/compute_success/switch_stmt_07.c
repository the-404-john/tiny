int main() {
    int x = 0;

    switch ( u8'a' ) {
        case u8'b':
            x = 1;
            break;

        case u8'a':
            x = 2;
            break;

        default:
            x = 3;
            break;
    }

    assert( x == 2 );

    return 0;
}
