enum Tmp {
    X,
    Y,
    Z
};

int main() {
    constexpr int x = X;

    assert( x == 0 );
    assert( x == X );

    static_assert( x == 0 );
    static_assert( x == X );

    return 0;
}
