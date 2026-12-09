int main() {
    signed char x = 0b0100'0000;

    for ( signed char i = 0; i < 8; ++i ) {
        switch ( i ) {
            case 0:
                assert( ( x >> i ) == 0b0100'0000 );
                break;

            case 1:
                assert( ( x >> i ) == 0b0010'0000 );
                break;

            case 2:
                assert( ( x >> i ) == 0b0001'0000 );
                break;

            case 3:
                assert( ( x >> i ) == 0b0000'1000 );
                break;

            case 4:
                assert( ( x >> i ) == 0b0000'0100 );
                break;

            case 5:
                assert( ( x >> i ) == 0b0000'0010 );
                break;

            case 6:
                assert( ( x >> i ) == 0b0000'0001 );
                break;

            case 7:
                assert( ( x >> i ) == 0b0000'0000 );
                break;
        }
    }

    return 0;
}
