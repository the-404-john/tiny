int main() {
    union Tmp {
        int x;
        union Tmp *y;
    };

    union Tmp x = { .y = nullptr };

    assert( x.y == nullptr );

    return 0;
}
