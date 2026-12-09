int main() {
    assert( alignof( struct { alignas( 16 ) char x; } ) == 16 );
    static_assert( alignof( struct { alignas( 16 ) char x; } ) == 16 );

    return 0;
}
