int main() {
    constexpr int x = ( -1 + 1 ) - 1 * 2 / 3 % -5;

    assert( x == 0 );
    static_assert( x == 0 );

    return 0;
}
