int main() {
    union Tmp {
        int x;
        union Tmp *y;
    } x = { .y = nullptr };

    assert( x.y == nullptr );

    return 0;
}
