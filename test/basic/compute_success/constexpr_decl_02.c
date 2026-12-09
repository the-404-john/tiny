int main() {
    constexpr int x = {};

    assert( x == 0 );
    static_assert( x == 0 );

    return 0;
}
