int main() {
    enum Tmp {
        X = 1,
        Y,
        Z
    };

    enum Tmp x = { };

    assert( x == 0 );

    assert( x != X );
    assert( x != Y );
    assert( x != Z );

    assert( 1 == X );
    assert( 2 == Y );
    assert( 3 == Z );

    return 0;
}
