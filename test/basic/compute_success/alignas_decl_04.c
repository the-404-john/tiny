struct Tmp_1 {
    alignas( long long int ) char x;
};

struct Tmp_2 {
    struct Tmp_1 x;
};

int main() {
    assert( alignof( struct Tmp_2 ) == alignof( long long int ) );
    static_assert( alignof( struct Tmp_2 ) == alignof( long long int ) );

    return 0;
}
