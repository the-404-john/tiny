union Tmp {
    int x;
    union Tmp *y;
};

int main() {
    constexpr union Tmp x = { .x = 0 };

    assert( x.x == 0 );
    static_assert( x.x == 0 );

    return 0;
}
