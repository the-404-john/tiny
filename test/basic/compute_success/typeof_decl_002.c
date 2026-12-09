int main() {
    typeof( signed char ) x;

    assert( sizeof( signed char ) == sizeof( x ) );
    static_assert( sizeof( signed char ) == sizeof( x ) );

    assert(
        sizeof( typeof( signed char ) ) == sizeof( signed char )
    );

    static_assert(
        sizeof( typeof( signed char ) ) == sizeof( signed char )
    );

    return 0;
}
