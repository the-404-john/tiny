int main() {
    typeof( char signed ) x;

    assert( sizeof( char signed ) == sizeof( x ) );
    static_assert( sizeof( char signed ) == sizeof( x ) );

    assert(
        sizeof( typeof( char signed ) ) == sizeof( char signed )
    );

    static_assert(
        sizeof( typeof( char signed ) ) == sizeof( char signed )
    );

    return 0;
}
