int main() {
    enum Tmp {
        X,
        Y,
        Z
    };

    enum Tmp x = { 0 };

    assert( x == 0 );
    assert( x == X );

    assert( x != Y );
    assert( x != Z );

    assert( 0 == X );
    assert( 1 == Y );
    assert( 2 == Z );

    return 0;
}
