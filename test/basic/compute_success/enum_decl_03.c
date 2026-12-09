int main() {
    enum Tmp : unsigned {
        X,
        Y,
        Z
    };

    unsigned x = X;

    assert( x == 0 );
    assert( x == X );

    assert( x != Y );
    assert( x != Z );

    assert( 0 == X );
    assert( 1 == Y );
    assert( 2 == Z );

    return 0;
}
