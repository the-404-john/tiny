int main() {
    int x = 0;

    switch ( u'a' ) {
        case u'b':
            x = 1;
            break;

        case u'a':
            x = 2;
            break;

        default:
            x = 3;
            break;
    }

    assert( x == 2 );

    return 0;
}
