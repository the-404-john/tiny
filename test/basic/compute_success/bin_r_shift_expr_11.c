int main() {
    signed short x = 0b0100'0000'0000'0000;

    for ( signed short i = 0; i < 16; ++i ) {
        switch ( i ) {
            case 0:
                assert( ( x >> i ) == 0b0100'0000'0000'0000 );
                break;

            case 1:
                assert( ( x >> i ) == 0b0010'0000'0000'0000 );
                break;

            case 2:
                assert( ( x >> i ) == 0b0001'0000'0000'0000 );
                break;

            case 3:
                assert( ( x >> i ) == 0b0000'1000'0000'0000 );
                break;

            case 4:
                assert( ( x >> i ) == 0b0000'0100'0000'0000 );
                break;

            case 5:
                assert( ( x >> i ) == 0b0000'0010'0000'0000 );
                break;

            case 6:
                assert( ( x >> i ) == 0b0000'0001'0000'0000 );
                break;

            case 7:
                assert( ( x >> i ) == 0b0000'0000'1000'0000 );
                break;

            case 8:
                assert( ( x >> i ) == 0b0000'0000'0100'0000 );
                break;

            case 9:
                assert( ( x >> i ) == 0b0000'0000'0010'0000 );
                break;

            case 10:
                assert( ( x >> i ) == 0b0000'0000'0001'0000 );
                break;

            case 11:
                assert( ( x >> i ) == 0b0000'0000'0000'1000 );
                break;

            case 12:
                assert( ( x >> i ) == 0b0000'0000'0000'0100 );
                break;

            case 13:
                assert( ( x >> i ) == 0b0000'0000'0000'0010 );
                break;

            case 14:
                assert( ( x >> i ) == 0b0000'0000'0000'0001 );
                break;

            case 15:
                assert( ( x >> i ) == 0b0000'0000'0000'0000 );
                break;
        }
    }

    return 0;
}
