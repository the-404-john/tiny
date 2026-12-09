int main() {
    signed long int x = 0x4000'0000'0000'0000l;

    for ( signed long int i = 0l; i < 64l; ++i ) {
        switch ( i ) {
            case 0:
                assert( ( x >> i ) == 0x4000'0000'0000'0000l );
                break;
            case 1:
                assert( ( x >> i ) == 0x2000'0000'0000'0000l );
                break;
            case 2:
                assert( ( x >> i ) == 0x1000'0000'0000'0000l );
                break;
            case 3:
                assert( ( x >> i ) == 0x0800'0000'0000'0000l );
                break;
            case 4:
                assert( ( x >> i ) == 0x0400'0000'0000'0000l );
                break;
            case 5:
                assert( ( x >> i ) == 0x0200'0000'0000'0000l );
                break;
            case 6:
                assert( ( x >> i ) == 0x0100'0000'0000'0000l );
                break;
            case 7:
                assert( ( x >> i ) == 0x0080'0000'0000'0000l );
                break;
            case 8:
                assert( ( x >> i ) == 0x0040'0000'0000'0000l );
                break;
            case 9:
                assert( ( x >> i ) == 0x0020'0000'0000'0000l );
                break;
            case 10:
                assert( ( x >> i ) == 0x0010'0000'0000'0000l );
                break;
            case 11:
                assert( ( x >> i ) == 0x0008'0000'0000'0000l );
                break;
            case 12:
                assert( ( x >> i ) == 0x0004'0000'0000'0000l );
                break;
            case 13:
                assert( ( x >> i ) == 0x0002'0000'0000'0000l );
                break;
            case 14:
                assert( ( x >> i ) == 0x0001'0000'0000'0000l );
                break;
            case 15:
                assert( ( x >> i ) == 0x0000'8000'0000'0000l );
                break;
            case 16:
                assert( ( x >> i ) == 0x0000'4000'0000'0000l );
                break;
            case 17:
                assert( ( x >> i ) == 0x0000'2000'0000'0000l );
                break;
            case 18:
                assert( ( x >> i ) == 0x0000'1000'0000'0000l );
                break;
            case 19:
                assert( ( x >> i ) == 0x0000'0800'0000'0000l );
                break;
            case 20:
                assert( ( x >> i ) == 0x0000'0400'0000'0000l );
                break;
            case 21:
                assert( ( x >> i ) == 0x0000'0200'0000'0000l );
                break;
            case 22:
                assert( ( x >> i ) == 0x0000'0100'0000'0000l );
                break;
            case 23:
                assert( ( x >> i ) == 0x0000'0080'0000'0000l );
                break;
            case 24:
                assert( ( x >> i ) == 0x0000'0040'0000'0000l );
                break;
            case 25:
                assert( ( x >> i ) == 0x0000'0020'0000'0000l );
                break;
            case 26:
                assert( ( x >> i ) == 0x0000'0010'0000'0000l );
                break;
            case 27:
                assert( ( x >> i ) == 0x0000'0008'0000'0000l );
                break;
            case 28:
                assert( ( x >> i ) == 0x0000'0004'0000'0000l );
                break;
            case 29:
                assert( ( x >> i ) == 0x0000'0002'0000'0000l );
                break;
            case 30:
                assert( ( x >> i ) == 0x0000'0001'0000'0000l );
                break;
            case 31:
                assert( ( x >> i ) == 0x0000'0000'8000'0000l );
                break;
            case 32:
                assert( ( x >> i ) == 0x0000'0000'4000'0000l );
                break;
            case 33:
                assert( ( x >> i ) == 0x0000'0000'2000'0000l );
                break;
            case 34:
                assert( ( x >> i ) == 0x0000'0000'1000'0000l );
                break;
            case 35:
                assert( ( x >> i ) == 0x0000'0000'0800'0000l );
                break;
            case 36:
                assert( ( x >> i ) == 0x0000'0000'0400'0000l );
                break;
            case 37:
                assert( ( x >> i ) == 0x0000'0000'0200'0000l );
                break;
            case 38:
                assert( ( x >> i ) == 0x0000'0000'0100'0000l );
                break;
            case 39:
                assert( ( x >> i ) == 0x0000'0000'0080'0000l );
                break;
            case 40:
                assert( ( x >> i ) == 0x0000'0000'0040'0000l );
                break;
            case 41:
                assert( ( x >> i ) == 0x0000'0000'0020'0000l );
                break;
            case 42:
                assert( ( x >> i ) == 0x0000'0000'0010'0000l );
                break;
            case 43:
                assert( ( x >> i ) == 0x0000'0000'0008'0000l );
                break;
            case 44:
                assert( ( x >> i ) == 0x0000'0000'0004'0000l );
                break;
            case 45:
                assert( ( x >> i ) == 0x0000'0000'0002'0000l );
                break;
            case 46:
                assert( ( x >> i ) == 0x0000'0000'0001'0000l );
                break;
            case 47:
                assert( ( x >> i ) == 0x0000'0000'0000'8000l );
                break;
            case 48:
                assert( ( x >> i ) == 0x0000'0000'0000'4000l );
                break;
            case 49:
                assert( ( x >> i ) == 0x0000'0000'0000'2000l );
                break;
            case 50:
                assert( ( x >> i ) == 0x0000'0000'0000'1000l );
                break;
            case 51:
                assert( ( x >> i ) == 0x0000'0000'0000'0800l );
                break;
            case 52:
                assert( ( x >> i ) == 0x0000'0000'0000'0400l );
                break;
            case 53:
                assert( ( x >> i ) == 0x0000'0000'0000'0200l );
                break;
            case 54:
                assert( ( x >> i ) == 0x0000'0000'0000'0100l );
                break;
            case 55:
                assert( ( x >> i ) == 0x0000'0000'0000'0080l );
                break;
            case 56:
                assert( ( x >> i ) == 0x0000'0000'0000'0040l );
                break;
            case 57:
                assert( ( x >> i ) == 0x0000'0000'0000'0020l );
                break;
            case 58:
                assert( ( x >> i ) == 0x0000'0000'0000'0010l );
                break;
            case 59:
                assert( ( x >> i ) == 0x0000'0000'0000'0008l );
                break;
            case 60:
                assert( ( x >> i ) == 0x0000'0000'0000'0004l );
                break;
            case 61:
                assert( ( x >> i ) == 0x0000'0000'0000'0002l );
                break;
            case 62:
                assert( ( x >> i ) == 0x0000'0000'0000'0001l );
                break;
            case 63:
                assert( ( x >> i ) == 0x0000'0000'0000'0000l );
                break;
        }
    }

    return 0;
}
