struct Tmp {
    alignas( long long int ) char x;
};

int main() {
    assert( alignof( struct Tmp ) == alignof( long long int ) );
    static_assert( alignof( struct Tmp ) == alignof( long long int ) );

    assert( sizeof( struct Tmp ) == alignof( long long int ) );
    static_assert( sizeof( struct Tmp ) == alignof( long long int ) );

    return 0;
}
