int main() {
    union Tmp {
        int x;
        union {
            float y;
            union Tmp *z;
        };
    };

    union Tmp x = { .z = nullptr };

    assert( x.z == nullptr );

    return 0;
}
