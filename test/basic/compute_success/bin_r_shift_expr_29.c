int main() {
    signed _BitInt( 4 ) x = 0b0100wb;

    for ( signed _BitInt( 4 ) i = 0; i < 4; ++i ) {
        switch ( i ) {
            case 0:
                assert( ( x >> i ) == 0b0100 );
                break;

            case 1:
                assert( ( x >> i ) == 0b0010 );
                break;

            case 2:
                assert( ( x >> i ) == 0b0001 );
                break;

            case 3:
                assert( ( x >> i ) == 0b0000 );
                break;
        }
    }

    return 0;
}
