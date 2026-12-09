int main() {
    int x = 0;

    switch ( L'a' ) {
        case L'b':
            x = 1;
            break;

        case L'a':
            x = 2;
            break;

        default:
            x = 3;
            break;
    }

    assert( x == 2 );

    return 0;
}
