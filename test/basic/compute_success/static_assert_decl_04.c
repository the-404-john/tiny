int main() {
    constexpr int x = 0;

    static_assert( x + 1 == 1 );

    return 0;
}

