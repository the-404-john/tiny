int main() {
    constexpr int x = { 0 };

    assert( x == 0 );
    static_assert( x == 0 );

    return 0;
}
