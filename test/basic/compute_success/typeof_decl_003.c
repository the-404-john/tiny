int main() {
    typeof( unsigned char ) x;

    assert( sizeof( unsigned char ) == sizeof( x ) );
    static_assert( sizeof( unsigned char ) == sizeof( x ) );

    assert(
        sizeof( typeof( unsigned char ) ) == sizeof( unsigned char )
    );

    static_assert(
        sizeof( typeof( unsigned char ) ) == sizeof( unsigned char )
    );

    return 0;
}
