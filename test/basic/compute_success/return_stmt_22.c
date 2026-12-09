int main() {
    while ( true ) {
        for ( int i = 0; i < 4; ++i ) {
            switch ( i ) {
                case 2: {
                    if ( true ) {
                        return 0;
                    }
                }

                default:
                    break;
            }
        }
    }

    return 1;
}
