int main() {
    int x = 0;

    switch ( U'a' ) {
        case U'b':
            x = 1;
            break;

        case U'a':
            x = 2;
            break;

        default:
            x = 3;
            break;
    }

    assert( x == 2 );

    return 0;
}
