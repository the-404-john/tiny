int main() {
    constexpr int x = 0;

    const int *y = &x;

    assert(  y == &x );
    assert( *y == 0  );

    static_assert( x == 0 );

    return 0;
}
