int main() {
    constexpr int x = '9' - '0';

    assert( x == 9 );
    static_assert( x == 9 );

    return 0;
}
