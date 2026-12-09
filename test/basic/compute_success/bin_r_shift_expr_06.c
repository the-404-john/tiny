int main() {
    unsigned char x = 0b1000'0000u;

    for ( unsigned char i = 0; i < 8; ++i ) {
        switch ( i ) {
            case 0:
                assert( ( x >> i ) == 0b1000'0000u );
                break;

            case 1:
                assert( ( x >> i ) == 0b0100'0000u );
                break;

            case 2:
                assert( ( x >> i ) == 0b0010'0000u );
                break;

            case 3:
                assert( ( x >> i ) == 0b0001'0000u );
                break;

            case 4:
                assert( ( x >> i ) == 0b0000'1000u );
                break;

            case 5:
                assert( ( x >> i ) == 0b0000'0100u );
                break;

            case 6:
                assert( ( x >> i ) == 0b0000'0010u );
                break;

            case 7:
                assert( ( x >> i ) == 0b0000'0001u );
                break;
        }
    }

    return 0;
}
