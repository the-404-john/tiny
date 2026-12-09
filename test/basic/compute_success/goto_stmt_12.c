int main() {
    int x = 0;

    switch ( 0 ) {
        case 0:
            goto success;

        case 1:
            x += 1;
success:
            x += 1;
            break;

        default:
            break;
    }

    assert( x == 1 );

    return 0;
}
