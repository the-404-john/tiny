enum Tmp {
    X,
    Y,
    Z
};

int foo( enum Tmp *x ) {
    assert( x != nullptr );

    assert( *x == 0 );
    assert( *x == X );

    *x = Y;

    assert( *x == 1 );
    assert( *x == Y );

    return 3;
}

int main() {
    enum Tmp x = X;

    assert( x == 0 );
    assert( x == X );

    assert( X == 0 );
    static_assert( X == 0 );

    assert( 3 == foo( &x ) );

    assert( x == 1 );
    assert( x == Y );

    assert( Y == 1 );
    static_assert( Y == 1 );

    return 0;
}
