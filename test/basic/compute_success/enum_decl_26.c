int foo() {
    enum Tmp {
        X,
        Y,
        Z = 3
    };

    return Z;
}

int main() {
    assert( 3 == foo() );

    enum Tmp {
        X,
        Y,
        Z = 4
    };

    assert( 3 == foo() );
    assert( 4 == Z );

    return 0;
}
