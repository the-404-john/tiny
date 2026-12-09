int main() {
    union Tmp {
        int x_1;
        union {
            float y;
            union Tmp *z;
        } x_2;
    };

    union Tmp x = { .x_2.z = nullptr };

    assert( x.x_2.z == nullptr );

    return 0;
}
