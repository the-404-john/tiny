int main() {
    typeof( short ) x;

    assert( sizeof( short ) == sizeof( x ) );
    static_assert( sizeof( short ) == sizeof( x ) );

    assert(
        sizeof( typeof( short ) ) == sizeof( short )
    );

    static_assert(
        sizeof( typeof( short ) ) == sizeof( short )
    );

    return 0;
}
