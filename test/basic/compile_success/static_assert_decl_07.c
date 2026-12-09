int main() {
    constexpr int x = 0;
    constexpr int y = 1;

    static_assert( x + y == y );

    return 0;
}
