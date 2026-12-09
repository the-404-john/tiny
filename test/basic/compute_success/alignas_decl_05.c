struct Tmp {
    alignas( 16 ) char x[ 3 ];
};

int main() {
    assert( alignof( struct Tmp ) == 16 );
    static_assert( alignof( struct Tmp ) == 16 );

    return 0;
}
