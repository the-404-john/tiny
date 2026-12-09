enum Tmp {
    X = 1,
    Y,
    Z
};

int main() {
    constexpr int x = X;

    assert( x == 1 );
    assert( x == X );

    static_assert( x == 1 );
    static_assert( x == X );

    return 0;
}
