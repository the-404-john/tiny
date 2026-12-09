enum Tmp : int {
    X,
    Y,
    Z
};

int main() {
    enum Tmp : unsigned {
        X = 1,
        Y,
        Z
    };

    enum Tmp x = X;

    assert( x == 1 );
    assert( x == X );

    assert( x != Y );
    assert( x != Z );

    assert( 1 == X );
    assert( 2 == Y );
    assert( 3 == Z );

    return 0;
}
