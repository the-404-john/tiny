struct Tmp {
    alignas( 16 ) char x;
};

int main() {
    assert( alignof( struct Tmp ) == 16 );
    static_assert( alignof( struct Tmp ) == 16 );

    assert( sizeof( struct Tmp ) == 16 );
    static_assert( sizeof( struct Tmp ) == 16 );

    return 0;
}
