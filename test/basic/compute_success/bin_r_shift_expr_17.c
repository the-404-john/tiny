int main() {
    signed int x = 0x4000'0000;

    for ( signed int i = 0; i < 32; ++i ) {
        switch ( i ) {
            case 0:
                assert( ( x >> i ) == 0x4000'0000 );
                break;

            case 1:
                assert( ( x >> i ) == 0x2000'0000 );
                break;

            case 2:
                assert( ( x >> i ) == 0x1000'0000 );
                break;

            case 3:
                assert( ( x >> i ) == 0x0800'0000 );
                break;

            case 4:
                assert( ( x >> i ) == 0x0400'0000 );
                break;

            case 5:
                assert( ( x >> i ) == 0x0200'0000 );
                break;

            case 6:
                assert( ( x >> i ) == 0x0100'0000 );
                break;

            case 7:
                assert( ( x >> i ) == 0x0080'0000 );
                break;

            case 8:
                assert( ( x >> i ) == 0x0040'0000 );
                break;

            case 9:
                assert( ( x >> i ) == 0x0020'0000 );
                break;

            case 10:
                assert( ( x >> i ) == 0x0010'0000 );
                break;

            case 11:
                assert( ( x >> i ) == 0x0008'0000 );
                break;

            case 12:
                assert( ( x >> i ) == 0x0004'0000 );
                break;

            case 13:
                assert( ( x >> i ) == 0x0002'0000 );
                break;

            case 14:
                assert( ( x >> i ) == 0x0001'0000 );
                break;

            case 15:
                assert( ( x >> i ) == 0x0000'8000 );
                break;

            case 16:
                assert( ( x >> i ) == 0x0000'4000 );
                break;

            case 17:
                assert( ( x >> i ) == 0x0000'2000 );
                break;

            case 18:
                assert( ( x >> i ) == 0x0000'1000 );
                break;

            case 19:
                assert( ( x >> i ) == 0x0000'0800 );
                break;

            case 20:
                assert( ( x >> i ) == 0x0000'0400 );
                break;

            case 21:
                assert( ( x >> i ) == 0x0000'0200 );
                break;

            case 22:
                assert( ( x >> i ) == 0x0000'0100 );
                break;

            case 23:
                assert( ( x >> i ) == 0x0000'0080 );
                break;

            case 24:
                assert( ( x >> i ) == 0x0000'0040 );
                break;

            case 25:
                assert( ( x >> i ) == 0x0000'0020 );
                break;

            case 26:
                assert( ( x >> i ) == 0x0000'0010 );
                break;

            case 27:
                assert( ( x >> i ) == 0x0000'0008 );
                break;

            case 28:
                assert( ( x >> i ) == 0x0000'0004 );
                break;

            case 29:
                assert( ( x >> i ) == 0x0000'0002 );
                break;

            case 30:
                assert( ( x >> i ) == 0x0000'0001 );
                break;

            case 31:
                assert( ( x >> i ) == 0x0000'0000 );
                break;
        }
    }

    return 0;
}
