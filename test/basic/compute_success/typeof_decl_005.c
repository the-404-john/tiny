int main() {
    typeof( char unsigned ) x;

    assert( sizeof( char unsigned ) == sizeof( x ) );
    static_assert( sizeof( char unsigned ) == sizeof( x ) );

    assert(
        sizeof( typeof( char unsigned ) ) == sizeof( char unsigned )
    );

    static_assert(
        sizeof( typeof( char unsigned ) ) == sizeof( char unsigned )
    );

    return 0;
}
