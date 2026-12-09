int main() {
    constexpr int x = 0;
    constexpr int y = 1;

    static_assert( x + y == 1 );

    return 0;
}

