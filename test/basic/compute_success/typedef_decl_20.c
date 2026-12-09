int main() {
    for ( int i = 1; i <= 4; ++i ) {
        typedef int X[ i ];

        X x = {};

        assert(
            _Generic( x,
                int *: 1,
                default: 0
            )
        );

        assert( sizeof( x ) == sizeof( X ) );
        assert( sizeof( typeof( x ) ) == sizeof( int[ i ] ) );
    }

    return 0;
}
