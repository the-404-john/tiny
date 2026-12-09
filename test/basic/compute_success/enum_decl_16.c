int main() {
    enum Tmp {
        X,
        Y = 2,
        Z
    };

    enum Tmp x = X;

    assert( x == 0 );
    assert( x == X );

    assert( x != Y );
    assert( x != Z );

    assert( 0 == X );
    assert( 2 == Y );
    assert( 3 == Z );

    return 0;
}
