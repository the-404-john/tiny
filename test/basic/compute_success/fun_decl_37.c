enum Tmp {
    X,
    Y,
    Z
};

int foo( enum Tmp x ) {
    assert( x == 0 );
    assert( x == X );

    x = Y;

    assert( x == Y );

    return 3;
}

int main() {
    enum Tmp x = X;

    assert( x == 0 );
    assert( x == X );

    assert( X == 0 );
    static_assert( X == 0 );

    assert( 3 == foo( x ) );

    assert( x == 0 );
    assert( x == X );

    assert( 3 == foo( 0 ) );

    assert( x == 0 );
    assert( x == X );

    return 0;
}
