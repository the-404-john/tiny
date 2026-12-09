int main() {
    constexpr int x_1 = 1;
    constexpr int x_2 = 2;
    constexpr int x_3 = 3;
    constexpr int x_4 = 4;

    constexpr int x[] = { x_1, x_2, x_3, x_4 };

    assert( x_1 == 1 );
    assert( x_2 == 2 );
    assert( x_3 == 3 );
    assert( x_4 == 4 );

    static_assert( x_1 == 1 );
    static_assert( x_2 == 2 );
    static_assert( x_3 == 3 );
    static_assert( x_4 == 4 );

    assert( x[ 0 ] == 1 );
    assert( x[ 0 ] == x_1 );

    assert( x[ 1 ] == 2 );
    assert( x[ 1 ] == x_2 );

    assert( x[ 2 ] == 3 );
    assert( x[ 2 ] == x_3 );

    assert( x[ 3 ] == 4 );
    assert( x[ 3 ] == x_4 );

    return 0;
}
