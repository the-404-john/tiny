struct Tmp {
    int x;
    int y;
};

int main() {
    constexpr struct Tmp x = { .x = 0, .y = 1 };

    assert( x.x == 0 );
    assert( x.y == 1 );

    static_assert( x.x == 0 );
    static_assert( x.y == 1 );

    return 0;
}
