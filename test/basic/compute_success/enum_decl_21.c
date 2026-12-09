enum Tmp {
    X,
    Y,
    Z
};

int main() {
    enum {
        X = 1,
        Y,
        Z
    };

    int x = X;

    assert( x == 1 );
    assert( x == X );

    assert( x != Y );
    assert( x != Z );

    assert( 1 == X );
    assert( 2 == Y );
    assert( 3 == Z );

    return 0;
}
