int main() {
    int x = 0;

    int a = 0;
    int b = 0;
    int c = 0;
    int d = 0;

    for ( int i = 0; i < 4; ++i ) {
        switch ( i ) {
            case 0:
                a = 1;
                break;

            case 1:
                b = 2;
                break;

            case 2:
                c = 3;
                break;

            default:
                d = 4;
                break;
        }

        x += 1;
    }

    assert( x == 4 );

    assert( a == 1 );
    assert( b == 2 );
    assert( c == 3 );
    assert( d == 4 );

    return 0;
}
