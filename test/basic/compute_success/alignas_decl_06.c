struct Tmp {
    unsigned x: 3;
    unsigned y: 1;
};

int main() {
    alignas( 16 ) struct Tmp x;

    assert( alignof( struct Tmp ) == alignof( unsigned ) );
    static_assert( alignof( struct Tmp ) == alignof( unsigned ) );

    return 0;
}
