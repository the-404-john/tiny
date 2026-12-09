int main() {
    enum Tmp {
        X,
        Y,
        Z = 4
    };

    enum Tmp x = X;

    assert( x == 0 );
    assert( x == X );

    assert( x != Y );
    assert( x != Z );

    assert( 0 == X );
    assert( 1 == Y );
    assert( 4 == Z );

    return 0;
}
