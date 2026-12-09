int main() {
    signed _BitInt( 4 ) x = 0b0001;

    for ( signed _BitInt( 4 ) i = 0; i < 3; ++i ) {
        switch ( i ) {
            case 0:
                assert( ( x << i ) == 0b0001 );
                break;

            case 1:
                assert( ( x << i ) == 0b0010 );
                break;

            case 2:
                assert( ( x << i ) == 0b0100 );
                break;
        }
    }

    return 0;
}
