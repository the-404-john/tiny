int main() {
    unsigned _BitInt( 4 ) x = 0b0001wbu;

    for ( unsigned _BitInt( 4 ) i = 0; i < 4; ++i ) {
        switch ( i ) {
            case 0:
                assert( ( x << i ) == 0b0001u );
                break;

            case 1:
                assert( ( x << i ) == 0b0010u );
                break;

            case 2:
                assert( ( x << i ) == 0b0100u );
                break;

            case 3:
                assert( ( x << i ) == 0b1000u );
                break;
        }
    }

    return 0;
}
