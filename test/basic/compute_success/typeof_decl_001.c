int main() {
    typeof( char ) x;
    const typeof( x ) y = '\0';

    assert(
        sizeof( typeof( char ) ) == sizeof( char )
    );

    static_assert(
        sizeof( typeof( char ) ) == sizeof( char )
    );

    assert( sizeof( char ) == sizeof( x ) );
    static_assert( sizeof( char ) == sizeof( x ) );

    assert( sizeof( char ) == sizeof( y ) );
    static_assert( sizeof( char ) == sizeof( y ) );

    assert( sizeof( x ) == sizeof( y ) );

    x = 'a';


    return 0;
}
