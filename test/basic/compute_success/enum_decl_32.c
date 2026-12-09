enum Tmp {
    X = 0,
    Y,
    Z
};

int main() {
    const enum Tmp x = X;

    assert( x == 0 );
    assert( x == X );

    return 0;
}
