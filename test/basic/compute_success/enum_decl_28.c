int main() {
    enum {
        A = 42
    };

    enum Tmp {
        X = A,
        Y,
        Z
    };

    enum Tmp y = X;

    assert( y == 42 );
    assert( y == X );

    assert( y != Y );
    assert( y != Z );

    assert( 42 == X );
    assert( 43 == Y );
    assert( 44 == Z );

    return 0;
}
