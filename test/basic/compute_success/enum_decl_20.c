enum Tmp_1 {
    X,
    Y,
    Z
};

int main() {
    enum Tmp_2 {
        X = 1,
        Y,
        Z
    };

    enum Tmp_2 x = X;

    assert( x == 1 );
    assert( x == X );

    assert( x != Y );
    assert( x != Z );

    assert( 1 == X );
    assert( 2 == Y );
    assert( 3 == Z );

    return 0;
}
