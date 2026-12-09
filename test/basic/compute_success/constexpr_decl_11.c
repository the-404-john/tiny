union Tmp {
    int x;
    union Tmp *y;
};

int main() {
    constexpr union Tmp x = { .y = nullptr };

    assert( x.y == nullptr );

    return 0;
}
