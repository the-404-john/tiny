int main() {
    unsigned int x = 0x8000'0000u;

    for ( unsigned int i = 0; i < 32; ++i ) {
        switch ( i ) {
            case 0:
                assert( ( x >> i ) == 0x8000'0000u );
                break;

            case 1:
                assert( ( x >> i ) == 0x4000'0000u );
                break;

            case 2:
                assert( ( x >> i ) == 0x2000'0000u );
                break;

            case 3:
                assert( ( x >> i ) == 0x1000'0000u );
                break;

            case 4:
                assert( ( x >> i ) == 0x0800'0000u );
                break;

            case 5:
                assert( ( x >> i ) == 0x0400'0000u );
                break;

            case 6:
                assert( ( x >> i ) == 0x0200'0000u );
                break;

            case 7:
                assert( ( x >> i ) == 0x0100'0000u );
                break;

            case 8:
                assert( ( x >> i ) == 0x0080'0000u );
                break;

            case 9:
                assert( ( x >> i ) == 0x0040'0000u );
                break;

            case 10:
                assert( ( x >> i ) == 0x0020'0000u );
                break;

            case 11:
                assert( ( x >> i ) == 0x0010'0000u );
                break;

            case 12:
                assert( ( x >> i ) == 0x0008'0000u );
                break;

            case 13:
                assert( ( x >> i ) == 0x0004'0000u );
                break;

            case 14:
                assert( ( x >> i ) == 0x0002'0000u );
                break;

            case 15:
                assert( ( x >> i ) == 0x0001'0000u );
                break;

            case 16:
                assert( ( x >> i ) == 0x0000'8000u );
                break;

            case 17:
                assert( ( x >> i ) == 0x0000'4000u );
                break;

            case 18:
                assert( ( x >> i ) == 0x0000'2000u );
                break;

            case 19:
                assert( ( x >> i ) == 0x0000'1000u );
                break;

            case 20:
                assert( ( x >> i ) == 0x0000'0800u );
                break;

            case 21:
                assert( ( x >> i ) == 0x0000'0400u );
                break;

            case 22:
                assert( ( x >> i ) == 0x0000'0200u );
                break;

            case 23:
                assert( ( x >> i ) == 0x0000'0100u );
                break;

            case 24:
                assert( ( x >> i ) == 0x0000'0080u );
                break;

            case 25:
                assert( ( x >> i ) == 0x0000'0040u );
                break;

            case 26:
                assert( ( x >> i ) == 0x0000'0020u );
                break;

            case 27:
                assert( ( x >> i ) == 0x0000'0010u );
                break;

            case 28:
                assert( ( x >> i ) == 0x0000'0008u );
                break;

            case 29:
                assert( ( x >> i ) == 0x0000'0004u );
                break;

            case 30:
                assert( ( x >> i ) == 0x0000'0002u );
                break;

            case 31:
                assert( ( x >> i ) == 0x0000'0001u );
                break;
        }
    }

    return 0;
}
